#!/bin/zsh
# Runs the daily job searches with Claude Code. Called by launchd at the time set in install.sh.
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
KB="${0:A:h:h:h}"   # this script lives in <pack>/jobs/_daily/
DAY=$(date +%Y-%m-%d)
LOGS="$KB/jobs/_daily/logs"
mkdir -p "$LOGS" "$KB/jobs/_startup-runs"

cd "$KB" || exit 1
open -ga "Google Chrome"   # Chrome tools need Chrome running
sleep 20

# 1. Target companies
caffeinate -i claude -p "$(cat "$KB/jobs/_daily/daily-search-prompt.md")" \
  --chrome --permission-mode auto > "$LOGS/$DAY.log" 2>&1
if [[ $? -eq 0 && -f "$KB/jobs/$DAY-search-notes.md" ]]; then MAIN="done"; else MAIN="FAILED"; fi
MSG="Companies: $MAIN."

# 2. Startups, only if the owner turned them on in preferences.md
if grep -qi '^Startup search: *yes' "$KB/preferences.md"; then
  caffeinate -i claude -p "$(cat "$KB/jobs/_daily/startup-search-prompt.md")" \
    --chrome --permission-mode auto > "$LOGS/$DAY-startups.log" 2>&1
  if [[ $? -eq 0 && -f "$KB/jobs/$DAY-startup-search-notes.md" ]]; then STARTUP="done"; else STARTUP="FAILED"; fi
  MSG="$MSG Startups: $STARTUP."
fi

osascript -e "display notification \"$MSG Logs in jobs/_daily/logs.\" with title \"Daily job search\""
