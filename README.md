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
- 2026-04-16 local fallback: downloaded `gemma-4-26B-A4B-it-UD-IQ4_NL.gguf` from `unsloth/gemma-4-26B-A4B-it-GGUF`, ran the fixture-only local hello flow, and saved a successful transcript at `transcripts/local-gemma-hello-20260416T102005Z.json`.
- 2026-04-16 local endpoint: `npm run local-llm:server` exposes `local-gemma-mailman` at `http://127.0.0.1:8001/v1`; a small OpenAI-compatible chat completion test succeeded.

Next setup step: wire the local `http://127.0.0.1:8001/v1` endpoint into OpenClaw as a local provider, or keep retrying `npm run openclaw:hello` after the hosted-provider cooldown clears.

## Local GGUF Fallback
If the hosted provider is unavailable, use a sandbox-only local model checkpoint before wiring a local provider into OpenClaw.

Target model:

```text
unsloth/gemma-4-26B-A4B-it-GGUF
gemma-4-26B-A4B-it-UD-IQ4_NL.gguf
```

Commands:

```sh
npm run local-llm:venv
npm run local-llm:check-model
npm run local-llm:download
npm run local-llm:hello
```

Local model files live under `models/` and are intentionally ignored by Git. Local transcripts still live under `transcripts/` and are also ignored by default.

This fallback has the same safety boundary as the OpenClaw hello flow: fixture-only input, no real mailbox, no credentials, and no email sending.

Optional local server:

```sh
npm run local-llm:server
```

By default this exposes an OpenAI-compatible local endpoint at `http://127.0.0.1:8001/v1` with model alias `local-gemma-mailman`.
