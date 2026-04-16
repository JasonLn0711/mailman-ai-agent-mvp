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

Reference command shape:

```sh
openclaw agent --message "Mailman hello flow: act as a safe email workflow assistant. Summarize what you would do for one sandbox mailbox, state that no email will be sent without explicit approval, and produce one JSONL-style action-log row." --thinking high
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
