#!/bin/zsh
# Install the nightly learning job as a launchd agent (03:30 every night) and set up the private store.
#   install.sh [--uninstall]
# The plist points at this checkout's nightly.sh, so `git pull` here updates the job.
set -eu
SKILL="${0:A:h:h}"
LABEL="com.claude-workflow.learn-from-corrections"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
STORE="${LEARN_STORE:-$HOME/.claude/taste}"
if [ "${1:-}" = "--uninstall" ]; then
  launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
  rm -f "$PLIST"; echo "removed $LABEL"; exit 0
fi
mkdir -p "$STORE"/{inbox,log,briefs,weekly,areas}
[ -d "$STORE/.git" ] || git -C "$STORE" init -q
[ -f "$STORE/.gitignore" ] || printf '*.run.log\n.nightly.lock/\ninbox/*.jsonl\n' > "$STORE/.gitignore"
[ -f "$STORE/config.json" ] || cat > "$STORE/config.json" <<JSON
{
  "account": "",
  "repos": {},
  "summary": {"slack_user": ""}
}
JSON
cat > "$PLIST" <<PL
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>$SKILL/scripts/nightly.sh</string></array>
  <key>EnvironmentVariables</key><dict>
    <key>PATH</key><string>$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin</string>
    <key>LEARN_STORE</key><string>$STORE</string>
  </dict>
  <key>StartCalendarInterval</key><dict><key>Hour</key><integer>3</integer><key>Minute</key><integer>30</integer></dict>
  <key>StandardOutPath</key><string>$HOME/Library/Logs/learn-from-corrections.log</string>
  <key>StandardErrorPath</key><string>$HOME/Library/Logs/learn-from-corrections.log</string>
</dict>
</plist>
PL
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
echo "installed $LABEL (03:30 nightly), store $STORE"
