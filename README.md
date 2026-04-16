# Mailman AI Agent MVP

This is the implementation workspace for the Mailman AI Agent MVP.

The planning, decision records, and agenda tracking live in the sibling repo:

```text
../planning-everything-track/
```

## Boundary
- This repo is for runnable implementation work.
- Do not store real mailbox credentials here.
- Do not connect a personal inbox for the hello-flow checkpoint.
- Start with fixtures before IMAP/SMTP.
- No email may be sent without explicit human approval.

## MVP Shape
- Entrypoint: local CLI chat first
- Mailbox path: one sandbox mailbox only
- Core flows:
  - summarize inbox
  - draft reply
  - human approval -> send or cancel

## First Checkpoint
Run one OpenClaw hello flow with a fake mailbox boundary and produce one action-log-shaped response.

Repeatable command:

```sh
npm run openclaw:hello
```

Acceptance criteria:
- The command returns a Mailman-shaped response.
- The response says no email will be sent without explicit approval.
- The response includes or describes one action-log row.
- No mailbox credential is used.
- No email is sent.

## Current Fixture
Use `fixtures/sandbox-mailbox.jsonl` as the first fake mailbox input.

The next implementation block should only prove the hello flow. Do not build the full inbox summary, draft reply, or send/cancel flow in the same block.

## Setup Status
- OpenClaw npm package: `openclaw@2026.4.14`
- Required runtime from npm metadata: Node `>=22.14.0`
- Workspace runtime target: Node `24` via `.nvmrc` or the `npx -p node@24` wrappers
- Local fixture check: `npm run check:fixture`
- 2026-04-16 result: fixture check passes with 3 fake messages.
- 2026-04-16 blocker: system Node is `v18.19.1`, and `npm install` fails because an OpenClaw dependency requires Node 20+.
- 2026-04-16 update: Node `v24.14.1` works through `npx -p node@24`; `npm run install:node24` installed OpenClaw and created `package-lock.json`.
- 2026-04-16 update: OpenClaw CLI is runnable through `npm run openclaw:version`, and profile `mailman-mvp` is configured to use `openai-codex/gpt-5.4` with Codex OAuth.
- 2026-04-16 current blocker: the sandbox hello-flow command reaches OpenClaw local agent execution, but the provider returns an OpenAI-Codex rate-limit cooldown. No real mailbox was connected and no email was sent.

Next setup step: retry `npm run openclaw:hello` after the provider cooldown clears, or configure an approved provider key / local model for the sandbox-only hello flow.
