# First 10 — Your First 10 Users, This Week

Built for **Merry Shipmas 2026** (Fetch.ai / ASI:One Agent Challenge).

Paste a product link. Get 10 concrete actions, 3 ready-to-post X posts and
2 outreach DMs to land your first 10 users this week.

## Try it

- **Web app (no signup, no API key):** https://t.ssyjs.cn/first10/
  Reads your product page title/description, classifies the product, and
  outputs 10 acquisition actions (why it fits, 3 exact steps, time cost,
  expected users, copy-ready script) plus 3 X posts and 2 DM scripts.
  Progress checkboxes persist locally; the whole plan exports as Markdown.
- **ASI:One agent:** the same plan inside an ASI:One conversation.
  Tell it (1) your product URL or one-line description, (2) who it's for,
  (3) your stage (0 users / a few / waitlist) and budget ($0 or up to $50).

Example prompt:

> My product is https://linear.app — issue tracking for software teams.
> Stage: 0 users. Budget: $0. Give me my first-10 plan.

## How Fetch.ai / ASI:One is used

`agent.py` is a Fetch.ai **uAgent** implementing the **Agent Chat Protocol
(ACP)** (`chat_protocol_spec`, `publish_manifest=True`), so it registers on
**Agentverse** and is discoverable and directly usable through **ASI:One**
with no separate frontend. Replies are generated with the ASI-1 model;
on Agentverse Hosted Agents, `ASI1_BASE_URL` / `ASI1_API_KEY` are injected
by the platform, so no key is stored in this repo. Without those variables
the agent still answers with its intake message instead of crashing.

## Run / test

### Agent (Agentverse hosted — the submitted form)

1. On [Agentverse](https://agentverse.ai), create a **Hosted Agent**
   (Blank Agent).
2. Paste the full contents of `agent.py` into the editor and **Start**.
3. Use **Chat with Agent** and send the example prompt above; you should
   get an acknowledgement, then the 10-action plan.

### Agent (local)

```bash
pip install -r requirements.txt
export ASI1_BASE_URL=https://api.asi1.ai/v1
export ASI1_API_KEY=<your key from https://asi1.ai/developer>
python agent.py
```

Without the two environment variables it runs in intake-only mode.

### Web app

Open `index.html` in a browser, or use the live version:
https://t.ssyjs.cn/first10/ — single file, zero setup, optional
bring-your-own LLM key stored only in your browser.

## Files

- `agent.py` — ACP uAgent for Agentverse / ASI:One (135 lines)
- `index.html` — single-file web companion
- `requirements.txt` — Python dependencies for local runs

## Built during the event

The whole app and agent were built inside the Shipmas window
(started 2026-12-12) after our first concept failed its user-validation
bar and we switched to this backup.
