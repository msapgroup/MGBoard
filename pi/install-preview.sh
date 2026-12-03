#!/bin/bash
# Run inside an ARM64 Raspberry Pi OS image or on a dedicated Pi OS Lite test device.
set -euo pipefail
test "$(id -u)" -eq 0
SRC="$(cd "$(dirname "$0")/.." && pwd)"
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y python3 chromium cage seatd dbus-user-session libpam-systemd fonts-dejavu-core
id mgboard >/dev/null 2>&1 || useradd --system --create-home --home-dir /var/lib/mgboard --shell /usr/sbin/nologin mgboard
for group in video render input; do
  getent group "$group" >/dev/null && usermod -aG "$group" mgboard
done
install -d -m 0755 /opt/mgboard
cp -r "$SRC/mgboard" "$SRC/web" "$SRC/templates" /opt/mgboard/
install -d -o mgboard -g mgboard -m 0750 /var/lib/mgboard/media
install -m 0644 "$SRC/pi/mgboard.service" "$SRC/pi/mgboard-kiosk.service" /etc/systemd/system/
install -m 0755 "$SRC/pi/kiosk.sh" /usr/local/bin/mgboard-kiosk
systemctl enable mgboard.service mgboard-kiosk.service
