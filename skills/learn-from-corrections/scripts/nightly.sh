#!/bin/zsh
# One night of learning: extract yesterday's messages, then a headless session sorts and acts.
#   nightly.sh [YYYY-MM-DD]   (default: yesterday)
# The store (default ~/.claude/taste, override with LEARN_STORE) is private and its own git repo.
# config.json there may name "account": the Claude config dir the headless run uses.
# LEARN_DRY_RUN=1 replays a day: briefs are written, no session is started and nothing is sent.
set -u
SKILL="${0:A:h:h}"
STORE="${LEARN_STORE:-$HOME/.claude/taste}"
DATE="${1:-$(date -v-1d +%F)}"
mkdir -p "$STORE"/{inbox,log,briefs,weekly,areas}
[ -d "$STORE/.git" ] || git -C "$STORE" init -q
# The raw day stays out of git and is kept two weeks: it can hold things nobody meant to keep.
grep -qx 'inbox/\*.jsonl' "$STORE/.gitignore" 2>/dev/null || printf '*.run.log\n.nightly.lock/\ninbox/*.jsonl\n' >> "$STORE/.gitignore"
find "$STORE/inbox" -name '*.jsonl' -mtime +14 -delete 2>/dev/null
LOCK="$STORE/.nightly.lock"
if ! mkdir "$LOCK" 2>/dev/null; then
  echo "$(date '+%F %T') another run holds $LOCK; stopping" >&2
  exit 0
fi
trap 'rmdir "$LOCK"' EXIT
RUNLOG="$STORE/log/$DATE.run.log"
{
  echo "== $(date '+%F %T') learning run for $DATE"
  python3 "$SKILL/scripts/extract.py" --date "$DATE" --out "$STORE/inbox/$DATE.jsonl" || exit 1
  if [ ! -s "$STORE/inbox/$DATE.jsonl" ]; then echo "no messages"; exit 0; fi
  ACCOUNT=$(python3 -c "import json,os;print(os.path.expanduser(json.load(open('$STORE/config.json')).get('account','')))" 2>/dev/null)
  PROMPT=$(sed -e "s#{{DATE}}#$DATE#g" -e "s#{{STORE}}#$STORE#g" -e "s#{{SKILL}}#$SKILL#g" -e "s#{{DRY_RUN}}#${LEARN_DRY_RUN:-0}#g" "$SKILL/references/nightly.md")
  cd "$STORE"
  # Sessions it starts must not look like children of this one.
  unset CLAUDECODE CLAUDE_CODE_ENTRYPOINT CLAUDE_JOB_DIR
  if [ -n "$ACCOUNT" ]; then export CLAUDE_CONFIG_DIR="$ACCOUNT"; fi
  "${CLAUDE_BIN:-$HOME/.local/bin/claude}" -p "$PROMPT" --permission-mode bypassPermissions \
      --add-dir "$SKILL" --add-dir "$SKILL/../handoff-to-new-session" --output-format text
  echo "== $(date '+%F %T') done (exit $?)"
} >>"$RUNLOG" 2>&1
