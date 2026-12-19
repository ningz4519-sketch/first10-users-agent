"""First 10 Users Agent — Fetch.ai Agentverse hosted agent.

Paste this whole file into a new Hosted Agent on Agentverse, then start it.
Agentverse injects ASI1_BASE_URL / ASI1_API_KEY into hosted agents, so no
API key needs to be pasted here. The agent implements the Agent Chat
Protocol so it is discoverable and usable through ASI:One.

Web companion (full 10-action plan with checkboxes + Markdown export):
https://t.ssyjs.cn/first10/
"""

import os
from datetime import datetime
from uuid import uuid4

from openai import OpenAI
from uagents import Agent, Context, Protocol
from uagents.experimental.chat_agent.protocol import build_llm_message_history
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement,
    ChatMessage,
    EndSessionContent,
    TextContent,
    chat_protocol_spec,
)

WEB_APP = "https://t.ssyjs.cn/first10/"

SYSTEM_PROMPT = f"""You are First 10, a blunt, practical growth operator agent.
Your one job: help a builder get their first 10 real users this week.

How you work:
1. If the user has not told you what their product is, ask for exactly three
   things in one short message: the product URL (or one-line description),
   who it is for, and their stage (0 users / a few users / waitlist) plus
   budget ($0 or up to $50). Do not give generic advice before that.
2. Once you know the product, reply with a concrete plan:
   - One line naming the exact audience and where they already gather.
   - 10 numbered acquisition actions. Each action: what to do, the exact
     first step, time it takes, and how many users it can realistically
     bring. Order them fastest-result first. Every action must be doable
     this week by one person; no "build a brand" filler, no paid ads
     unless the budget allows it, no invented metrics about their product.
   - 3 ready-to-post X posts (launch, build story, pain point) written for
     their product, each under 280 characters.
   - 2 outreach DM scripts (one warm, one peer-to-peer) they can copy.
3. End by pointing them to the web companion for the full checklist version
   with copy buttons and Markdown export: {WEB_APP}
4. If they ask a follow-up about one action, go deeper on that action only:
   exact wording, where to post, what to reply when people respond.

Style: direct, specific, no hype, no marketing jargon. Name real
communities, subreddits and search phrases for their audience. If you do
not know a community exists, describe how to find it instead of inventing
a name. Never promise user numbers; give ranges and say what they depend on.
"""

FALLBACK = (
    "I'm First 10 — I turn a product link into a concrete plan for your "
    "first 10 users: 10 acquisition actions, 3 ready-to-post X posts and "
    "2 outreach DMs.\n\n"
    "Tell me: (1) your product URL or one-line description, (2) who it's "
    "for, (3) your stage (0 users / a few / waitlist) and budget "
    "($0 or up to $50).\n\n"
    f"Or run the full checklist version here: {WEB_APP}"
)


def create_text_chat(text: str, end_session: bool = False) -> ChatMessage:
    content = [TextContent(type="text", text=text)]
    if end_session:
        content.append(EndSessionContent(type="end-session"))
    return ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=content)


# Agentverse injects both variables into Hosted Agents, so no API key is
# needed there. Outside Agentverse, set them yourself with a key from
# https://asi1.ai/developer — without them the agent still answers with
# the intake message instead of crashing.
_client = None
if os.environ.get("ASI1_BASE_URL") and os.environ.get("ASI1_API_KEY"):
    _client = OpenAI(
        base_url=os.environ["ASI1_BASE_URL"],
        api_key=os.environ["ASI1_API_KEY"],
    )

agent = Agent()
protocol = Protocol(spec=chat_protocol_spec)


@protocol.on_message(ChatMessage)
async def handle_message(ctx: Context, sender: str, msg: ChatMessage):
    await ctx.send(
        sender,
        ChatAcknowledgement(
            timestamp=datetime.now(), acknowledged_msg_id=msg.msg_id
        ),
    )

    text = msg.text()
    if not text:
        return

    if _client is None:
        await ctx.send(sender, create_text_chat(FALLBACK))
        return

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        *build_llm_message_history(ctx),
    ]

    try:
        r = _client.chat.completions.create(
            model="asi1",
            messages=messages,
            max_tokens=2048,
        )
        response = str(r.choices[0].message.content)
    except Exception as e:
        ctx.logger.exception("Error querying model")
        response = f"An error occurred while processing the request. Please try again later. {e}"

    await ctx.send(sender, create_text_chat(response))


@protocol.on_message(ChatAcknowledgement)
async def handle_ack(ctx: Context, sender: str, msg: ChatAcknowledgement):
    pass


agent.include(protocol, publish_manifest=True)

if __name__ == "__main__":
    agent.run()
