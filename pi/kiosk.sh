#!/bin/bash
set -eu
export XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-/run/user/$(id -u)}"
for i in $(seq 1 30); do
  if python3 -c 'import urllib.request; urllib.request.urlopen("http://127.0.0.1:8080/api/templates",timeout=2)' >/dev/null 2>&1; then break; fi
  sleep 1
done
exec /usr/bin/cage -- /usr/bin/chromium --ozone-platform=wayland --kiosk --no-first-run --disable-session-crashed-bubble http://127.0.0.1:8080/display
