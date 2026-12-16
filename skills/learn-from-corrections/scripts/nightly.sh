#!/bin/zsh
# One night of learning: extract a day's messages, then a headless session sorts and acts.
#   nightly.sh                every day of the last week that has no log yet, oldest first
#   nightly.sh YYYY-MM-DD     that one day
# A day that failed (no account had usage left, the Mac was off) is tried again the next night.
# The store (default ~/.claude/taste, override with LEARN_STORE) is private and its own git repo.
# config.json there may name "account": the Claude config dir the headless run uses.
# LEARN_DRY_RUN=1 replays a day: briefs are written, no session is started and nothing is sent.
set -u
SELF="${0:A}"
SKILL="${SELF:h:h}"
STORE="${LEARN_STORE:-$HOME/.claude/taste}"
DATE="${1:-}"
CLAUDE="${CLAUDE_BIN:-$HOME/.local/bin/claude}"
export LEARN_DRY_RUN="${LEARN_DRY_RUN:-0}"
# A replay writes logs like a real night, so in the real store it would mark those days done and
# the real night would skip them. Replays name their day and their own store.
if [ "$LEARN_DRY_RUN" = 1 ] && { [ -z "$DATE" ] || [ -z "${LEARN_STORE:-}" ]; }; then
  echo "A dry run needs a date and its own LEARN_STORE." >&2
  exit 2
fi
mkdir -p "$STORE"/{inbox,log,briefs,weekly,areas}
[ -d "$STORE/.git" ] || git -C "$STORE" init -q
# The raw day stays out of git and is kept two weeks: it can hold things nobody meant to keep.
grep -qx 'inbox/\*.jsonl' "$STORE/.gitignore" 2>/dev/null || printf '*.run.log\n.nightly.lock/\ninbox/*.jsonl\nFAILED\n' >> "$STORE/.gitignore"
grep -qx 'weekly/\*.sent' "$STORE/.gitignore" 2>/dev/null || printf 'weekly/*.sent\n' >> "$STORE/.gitignore"
find "$STORE/inbox" -name '*.jsonl' -mtime +14 -delete 2>/dev/null
# The first commit dates the store, so the catch-up below knows which days are its own even
# when the very first night fails.
git -C "$STORE" rev-parse -q --verify HEAD >/dev/null || { git -C "$STORE" add .gitignore && git -C "$STORE" commit -qm "store created"; }

# One run at a time. A lock left by a killed run is taken over once its process is gone.
# A day run by the catch-up loop below shares that loop's lock.
LOCK="$STORE/.nightly.lock"
if [ -n "${LEARN_ONE_DAY:-}" ]; then :; elif ! mkdir "$LOCK" 2>/dev/null; then
  OWNER=$(cat "$LOCK/pid" 2>/dev/null)
  if [ -n "$OWNER" ] && kill -0 "$OWNER" 2>/dev/null; then
    echo "$(date '+%F %T') run $OWNER is still going; stopping" >&2
    exit 0
  fi
  echo "$(date '+%F %T') taking over a stale lock from ${OWNER:-an unknown run}" >&2
fi
if [ -z "${LEARN_ONE_DAY:-}" ]; then
  echo $$ > "$LOCK/pid"
  trap 'rm -rf "$LOCK"' EXIT
fi

stop_tree() {  # the process and everything under it, so the claude run stops with its day
  local kid
  for kid in $(pgrep -P "$1"); do stop_tree "$kid"; done
  kill -TERM "$1" 2>/dev/null
}
# run_capped <seconds> <command…>: a Claude run that hangs (a connector waiting for a sign-in nobody
# gives at 03:30) is stopped after its time, so one account can never hold the night, and the lock
# every later night, for good.
run_capped() {
  local secs=$1 pid dog code
  shift
  "$@" &
  pid=$!
  ( sleep "$secs"; echo "(stopped after ${secs}s)"; stop_tree "$pid" ) &
  dog=$!
  wait "$pid"
  code=$?
  stop_tree "$dog"
  return $code
}

# send_weeklies: every weekly summary of the last two weeks not yet sent goes to the person as a
# Slack DM, from a run that may use that one tool. Not every account has Slack connected, so each
# account is tried until one says it sent; one that says NOT SENT (or can't run) hands on to the
# next. An unsent summary is tried again the next night.
send_weeklies() {
  local slack_user week acct seen="" out
  [ "$LEARN_DRY_RUN" = 0 ] || return 0
  slack_user=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1])).get('summary',{}).get('slack_user',''))" "$STORE/config.json" 2>/dev/null)
  [ -n "$slack_user" ] || return 0
  for week in $(find "$STORE/weekly" -name '*-W*.md' -mtime -14 2>/dev/null | sort); do
    [ -f "${week%.md}.sent" ] && continue
    for acct in "$HOME"/.claude "$HOME"/.claude-*(N/); do
      acct=${acct:A}
      [[ " $seen " == *" $acct:${week:t} "* ]] && continue
      seen+=" $acct:${week:t}"
      [ -f "$acct/settings.json" ] || [ -f "$acct/.claude.json" ] || continue
      out=$(cd "$STORE" && export LEARN_WEEKLY=1 CLAUDE_CONFIG_DIR="$acct" && run_capped "${LEARN_SEND_SECONDS:-180}" "$CLAUDE" -p "Send this text, unchanged, as one Slack direct message to the Slack user $slack_user with the slack_send_message tool. If it was sent, reply with exactly SENT; if you have no such tool or it failed, reply with exactly NOT SENT. Do nothing else.

$(cat "$week")" --allowedTools mcp__claude_ai_Slack__slack_send_message --output-format text 2>&1)
      echo "weekly ${week:t} on ${acct:t}: $(printf '%s' "$out" | tail -1 | cut -c1-80)"
      # A reply that says it was sent, in any wording, stops here: a second account would send it twice.
      if printf '%s' "$out" | grep -qiw 'not sent'; then continue; fi
      if printf '%s' "$out" | grep -qiw 'sent'; then touch "${week%.md}.sent"; break; fi
    done
    [ -f "${week%.md}.sent" ] || echo "weekly ${week:t} not sent; tried again next night"
  done
}

# Without a date: every day of the last week with no log yet, from the store's first day on,
# oldest first because repeats are counted in order. It stops at the first failure, which keeps
# its FAILED note; the note goes only when nothing is left.
if [ -z "$DATE" ]; then
  CREATED=$(git -C "$STORE" log --reverse --format=%ad --date=short | head -1)
  FIRST=$(date -j -v-1d -f %F "$CREATED" +%F)
  for back in 7 6 5 4 3 2 1; do
    DAY=$(date -v-${back}d +%F)
    [[ "$DAY" < "$FIRST" ]] && continue
    if [ -n "$(git -C "$STORE" ls-files "log/$DAY.md")" ]; then
      # A Saturday is done only with its weekly summary, which the run writes after the log.
      [ "$(date -j -f %F "$DAY" +%u)" = 6 ] || continue
      [ -n "$(git -C "$STORE" ls-files "weekly/$(date -j -f %F "$DAY" +%G-W%V).md")" ] && continue
    fi
    # The day runs as a child; its pid holds the lock while it runs, and stopping this loop stops
    # it, so a stopped night can never leave a day running beside the next night's copy of it.
    LEARN_ONE_DAY=1 zsh "$SELF" "$DAY" &
    CHILD=$!
    echo $CHILD > "$LOCK/pid"
    trap 'stop_tree $CHILD; wait $CHILD 2>/dev/null; rm -rf "$LOCK"; exit 1' TERM INT HUP
    wait $CHILD || exit 1
    echo $$ > "$LOCK/pid"
  done
  send_weeklies >> "$STORE/log/weekly-send.run.log" 2>&1
  rm -f "$STORE/FAILED"
  exit 0
fi

RUNLOG="$STORE/log/$DATE.run.log"
fail() {  # A failure must be seen: the store's FAILED note is shown at the start of every session.
  # Only the step and the rerun command: the log's lines can quote pasted text, and this note is shown in every session.
  echo "The nightly learning job failed for $DATE: $1 (details in $RUNLOG). The next night tries it again; to run it now: $SELF $DATE" > "$STORE/FAILED"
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
    ( export CLAUDE_CONFIG_DIR="$acct"; run_capped "${LEARN_DAY_SECONDS:-2700}" "$CLAUDE" "$@" ) >"$out" 2>&1
    code=$?
    cat "$out"
    if [ $code = 0 ]; then echo "(ran on ${acct:t})"; rm -f "$out"; return 0; fi
    # Move on only from a run that refused at the start. One that stopped halfway has changed the
    # store, or started sessions, and running it again elsewhere would do that work twice.
    if ! grep -qiE "limit|log ?in|authenticate|credit|overloaded|stopped after" "$out" \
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
  if [ ! -s "$STORE/inbox/$DATE.jsonl" ]; then
    echo "no messages"
    printf '# Learn: %s\n\nNo messages that day.\n' "$DATE" > "$STORE/log/$DATE.md"
    git -C "$STORE" add "log/$DATE.md" && git -C "$STORE" commit -qm "learn: $DATE (no messages)"
    [ -n "${LEARN_ONE_DAY:-}" ] || rm -f "$STORE/FAILED"
    exit 0
  fi
  cd "$STORE"
  # Sessions it starts must not look like children of this one.
  unset CLAUDECODE CLAUDE_CODE_ENTRYPOINT CLAUDE_JOB_DIR
  # The run reads pasted customer text, so it gets no connectors at all: no Slack, mail, Linear
  # or ops tools it could be talked into using. Files, git and starting sessions are all it needs.
  on_any_account -p "$(fill "$SKILL/references/nightly.md")" --permission-mode bypassPermissions \
      --strict-mcp-config --mcp-config '{"mcpServers":{}}' \
      --add-dir "$SKILL" --add-dir "$SKILL/../handoff-to-new-session" --output-format text \
    || fail "the headless run stopped with an error, or no account was signed in with usage left"
  [ -n "$(git -C "$STORE" ls-files "log/$DATE.md")" ] || fail "the run ended without committing log/$DATE.md"

  [ -n "${LEARN_ONE_DAY:-}" ] || send_weeklies
  [ -n "${LEARN_ONE_DAY:-}" ] || rm -f "$STORE/FAILED"
  echo "== $(date '+%F %T') done"
} >>"$RUNLOG" 2>&1
