# MGBoard OS — first boot and installation acceptance criteria

Primary distribution: MGBoard-OS-arm64.img.xz, based on Raspberry Pi OS Lite 64-bit, with SHA-256 checksum. Native installer remains an alternative. Support Pi 4/5, microSD and compatible USB boot drives. Flashing erases the selected boot drive; attached media drives must never be formatted automatically.

## First boot
- Expand boot filesystem, generate unique machine and device credentials, start services and lightweight HDMI kiosk automatically.
- Detect Ethernet DHCP; show the actual reachable IP address and port, mgboard.local where supported, network status and browser setup instructions on HDMI. No keyboard, mouse, SSH or terminal required.
- If no usable network, create a temporary WPA2/WPA3-compatible setup hotspot with unique random password displayed locally; display its actual address. Restrict hotspot access to setup; do not bridge to other networks.
- Provide browser Wi-Fi scan, password entry, Ethernet/Wi-Fi, DHCP/static and rollback if new settings fail. Close setup hotspot after confirmed successful connection. Show new IP on HDMI.
- Initial application login ADMIN / MGBOARD; mandatory password change before privileged operations. Do not display credentials after setup. Rate-limit login and protect setup from unauthorized completion using a locally displayed one-time pairing code. No default SSH password.
- Wizard: account, network, region/time zone, storage auto-mount and SMB, display orientation, screen/template and playlist. Finish Setup & Launch Display switches HDMI to assigned content.
- Persist completion state. Subsequent boots resume display without human login. Admin can access network status and change settings in browser; registered display uses restricted device token. Recover after interruption and continue local content offline.

## Release gates
Test fresh flash, boot expansion, Ethernet, Wi-Fi-only hotspot, failed network rollback, password change, browser setup from phone and PC, USB auto-mount, SMB reconnect, reboot and power-loss recovery on Pi 4 and Pi 5. Verify published image checksum. Capture actual first-boot, flashing, wizard, login, sidebar and display screenshots with realistic sample data and approved charcoal/teal branding. README should focus on benefits, installation and how each feature works. No release readiness claims before validation.
