#!/bin/zsh
# One night of learning: extract yesterday's messages, then a headless session sorts and acts.
#   nightly.sh [YYYY-MM-DD]   (default: yesterday)
# The store (default ~/.claude/taste, override with LEARN_STORE) is private and its own git repo.
# config.json there may name "account": the Claude config dir the headless run uses.
# LEARN_DRY_RUN=1 replays a day: briefs are written, no session is started and nothing is sent.
set -u
SELF="${0:A}"
SKILL="${SELF:h:h}"
STORE="${LEARN_STORE:-$HOME/.claude/taste}"
DATE="${1:-$(date -v-1d +%F)}"
CLAUDE="${CLAUDE_BIN:-$HOME/.local/bin/claude}"
export LEARN_DRY_RUN="${LEARN_DRY_RUN:-0}"
mkdir -p "$STORE"/{inbox,log,briefs,weekly,areas}
[ -d "$STORE/.git" ] || git -C "$STORE" init -q
# The raw day stays out of git and is kept two weeks: it can hold things nobody meant to keep.
grep -qx 'inbox/\*.jsonl' "$STORE/.gitignore" 2>/dev/null || printf '*.run.log\n.nightly.lock/\ninbox/*.jsonl\nFAILED\n' >> "$STORE/.gitignore"
find "$STORE/inbox" -name '*.jsonl' -mtime +14 -delete 2>/dev/null

# One run at a time. A lock left by a killed run is taken over once its process is gone.
LOCK="$STORE/.nightly.lock"
if ! mkdir "$LOCK" 2>/dev/null; then
  OWNER=$(cat "$LOCK/pid" 2>/dev/null)
  if [ -n "$OWNER" ] && kill -0 "$OWNER" 2>/dev/null; then
    echo "$(date '+%F %T') run $OWNER is still going; stopping" >&2
    exit 0
  fi
  echo "$(date '+%F %T') taking over a stale lock from ${OWNER:-an unknown run}" >&2
fi
echo $$ > "$LOCK/pid"
trap 'rm -rf "$LOCK"' EXIT

RUNLOG="$STORE/log/$DATE.run.log"
fail() {  # A failure must be seen: the store's FAILED note is shown at the start of every session.
  # Only the step and the rerun command: the log's lines can quote pasted text, and this note is shown in every session.
  echo "The nightly learning job failed for $DATE: $1 (details in $RUNLOG). Run it again with: $SELF $DATE" > "$STORE/FAILED"
  echo "FAILED: $1" >> "$RUNLOG"
  exit 1
}
# on_any_account <claude args…>: run claude on the first local account that is signed in and has
# usage left. Accounts run out (a weekly limit) or lose their login, and nobody is there to fix it
# at 03:30, so the job moves on to the next one. config.json "account" is tried first.
on_any_account() {
  local preferred acct seen="" tried=0 out code before
  preferred=$(python3 -c "import json,os,sys;print(os.path.expanduser(json.load(open(sys.argv[1])).get('account','')))" "$STORE/config.json" 2>/dev/null)
  out=$(mktemp)
  for acct in $preferred "$HOME"/.claude "$HOME"/.claude-*(N/); do
    acct=${acct:A}
    [[ " $seen " == *" $acct "* ]] && continue
    seen+=" $acct"
    [ -f "$acct/settings.json" ] || [ -f "$acct/.claude.json" ] || continue
    tried=$((tried + 1))
    before=$(git -C "$STORE" rev-parse HEAD 2>/dev/null; git -C "$STORE" status --porcelain)
    CLAUDE_CONFIG_DIR="$acct" "$CLAUDE" "$@" >"$out" 2>&1
    code=$?
    cat "$out"
    if [ $code = 0 ]; then echo "(ran on ${acct:t})"; rm -f "$out"; return 0; fi
    # Move on only from a run that refused at the start. One that stopped halfway has changed the
    # store, or started sessions, and running it again elsewhere would do that work twice.
    if ! grep -qiE "limit|log ?in|authenticate|credit|overloaded" "$out" \
       || [ "$before" != "$(git -C "$STORE" rev-parse HEAD 2>/dev/null; git -C "$STORE" status --porcelain)" ]; then
      rm -f "$out"; return 1
    fi
    echo "(${acct:t} can't run now; trying the next account)"
  done
  rm -f "$out"
  echo "no account could run ($tried tried)"
  return 1
}
fill() {  # fill <template>: the template with {{DATE}} {{STORE}} {{SKILL}} {{DRY_RUN}} filled in
  python3 - "$1" "$DATE" "$STORE" "$SKILL" "$LEARN_DRY_RUN" <<'PY'
import sys
text = open(sys.argv[1]).read()
for key, value in zip(("DATE", "STORE", "SKILL", "DRY_RUN"), sys.argv[2:]):
    text = text.replace("{{%s}}" % key, value)
print(text)
PY
}

{
  echo "== $(date '+%F %T') learning run for $DATE (dry run: $LEARN_DRY_RUN)"
  python3 "$SKILL/scripts/extract.py" --date "$DATE" --out "$STORE/inbox/$DATE.jsonl" || fail "reading the logs"
  if [ ! -s "$STORE/inbox/$DATE.jsonl" ]; then echo "no messages"; rm -f "$STORE/FAILED"; exit 0; fi
  cd "$STORE"
  # Sessions it starts must not look like children of this one.
  unset CLAUDECODE CLAUDE_CODE_ENTRYPOINT CLAUDE_JOB_DIR
  # The run reads pasted customer text, so it gets no connectors at all: no Slack, mail, Linear
  # or ops tools it could be talked into using. Files, git and starting sessions are all it needs.
  on_any_account -p "$(fill "$SKILL/references/nightly.md")" --permission-mode bypassPermissions \
      --strict-mcp-config --mcp-config '{"mcpServers":{}}' \
      --add-dir "$SKILL" --add-dir "$SKILL/../handoff-to-new-session" --output-format text \
    || fail "the headless run stopped with an error, or no account was signed in with usage left"
  git -C "$STORE" log -1 --format=%s | grep -q "$DATE" || fail "the run ended without committing $DATE"

  # The weekly summary is sent by a second run that can use one tool: a Slack message.
  WEEK=$(date -j -f %F "$DATE" +%G-W%V)
  SLACK_USER=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1])).get('summary',{}).get('slack_user',''))" "$STORE/config.json" 2>/dev/null)
  if [ "$LEARN_DRY_RUN" = 0 ] && [ -f "$STORE/weekly/$WEEK.md" ] && [ ! -f "$STORE/weekly/$WEEK.sent" ] && [ -n "$SLACK_USER" ]; then
    # Not every account has Slack connected, so the note counts as sent only when the run says so.
    SENT=$(LEARN_WEEKLY=1 on_any_account -p "Send this text, unchanged, as one Slack direct message to the Slack user $SLACK_USER with the slack_send_message tool. If it was sent, reply with exactly SENT; if you have no such tool or it failed, reply NOT SENT. Do nothing else.

$(cat "$STORE/weekly/$WEEK.md")" --allowedTools mcp__claude_ai_Slack__slack_send_message --output-format text)
    echo "$SENT"
    if printf '%s\n' "$SENT" | grep -qx 'SENT'; then touch "$STORE/weekly/$WEEK.sent"; else echo "weekly summary not sent; it is in weekly/$WEEK.md"; fi
  fi
  rm -f "$STORE/FAILED"
  echo "== $(date '+%F %T') done"
} >>"$RUNLOG" 2>&1
