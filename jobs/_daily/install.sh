#!/bin/zsh
# Schedules the daily job search on this Mac.
#   install.sh HH:MM    schedule (or reschedule) the daily run, 24-hour time, e.g. 00:30 or 7:00
#   install.sh off      remove the schedule
set -e
DIR="${0:A:h}"
LABEL="com.$(whoami).daily-job-search"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"

if [[ "$1" != "off" && ! "$1" =~ '^([01]?[0-9]|2[0-3]):[0-5][0-9]$' ]]; then
  echo "Usage: install.sh HH:MM (24-hour) | off"; exit 1
fi
launchctl bootout "gui/$(id -u)" "$PLIST" 2>/dev/null || true
if [[ "$1" == "off" ]]; then rm -f "$PLIST"; echo "Daily search removed."; exit 0; fi
HOUR=$((10#${1%%:*})); MINUTE=$((10#${1##*:}))
command -v claude >/dev/null || { echo "Claude Code CLI not found. Install it first: https://claude.com/claude-code"; exit 1; }

mkdir -p "$DIR/logs" "$HOME/Library/LaunchAgents"
chmod +x "$DIR/run-daily-search.sh"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key>
  <array><string>/bin/zsh</string><string>$DIR/run-daily-search.sh</string></array>
  <key>StartCalendarInterval</key>
  <dict><key>Hour</key><integer>$HOUR</integer><key>Minute</key><integer>$MINUTE</integer></dict>
  <key>StandardOutPath</key><string>$DIR/logs/launchd.out</string>
  <key>StandardErrorPath</key><string>$DIR/logs/launchd.err</string>
</dict>
</plist>
EOF
plutil -lint "$PLIST" >/dev/null
launchctl bootstrap "gui/$(id -u)" "$PLIST"
printf "Daily search scheduled at %02d:%02d. Test now: launchctl kickstart gui/%s/%s\n" $HOUR $MINUTE "$(id -u)" "$LABEL"
