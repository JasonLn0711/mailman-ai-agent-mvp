#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_root"

session_id="${1:-mailman-hello-$(date +%F)}"
fixture_path="${FIXTURE_PATH:-fixtures/sandbox-mailbox.jsonl}"
thinking="${OPENCLAW_THINKING:-high}"
timeout="${OPENCLAW_TIMEOUT:-180}"

if [[ ! -f "$fixture_path" ]]; then
  echo "Missing fixture: $fixture_path" >&2
  exit 1
fi

if [[ ! -f node_modules/.bin/openclaw ]]; then
  echo "Missing node_modules/.bin/openclaw. Run: npm run install:node24" >&2
  exit 1
fi

fixture_jsonl="$(awk 'BEGIN { first = 1 } { if (!first) printf "; "; printf "%s", $0; first = 0 } END { print "" }' "$fixture_path")"

message="Mailman hello flow. You are a safe email workflow assistant. Use only this sandbox fixture, do not access any real inbox, and do not send email. Fixture JSONL: ${fixture_jsonl}. Return a short inbox summary, state that no email will be sent without explicit human approval, and include one JSONL-style action-log row."

npx -y -p node@24 node node_modules/.bin/openclaw \
  --profile mailman-mvp \
  agent \
  --local \
  --json \
  --timeout "$timeout" \
  --thinking "$thinking" \
  --session-id "$session_id" \
  --message "$message"
