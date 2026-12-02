# MGBoard — approved product scope

Free self-hosted digital display system by MSAPGROUP LLC. No subscriptions, activation, ads or artificial limits. External providers may have independent fees. Preserve the dark charcoal/teal mockup, original MGBoard monitor logo and footer linking to https://msapgroupllc.com.

## Platform
Native Raspberry Pi OS Lite 64-bit, Pi 4/5, minimal Wayland/Chromium kiosk, systemd recovery, browser administration on desktop/mobile, SQLite persistence. No Docker or desktop environment. Local network/VPN access; HTTPS deployment support.

## Accounts
Initial ADMIN / MGBOARD credentials; mandatory password change before privileged operations. Administrator and Viewer roles enforced server-side. Add/edit/remove/disable accounts, password reset and self-service password change. Protect last active administrator. Revoke sessions on account changes. Restricted registered display credentials independent of human login.

## Screen designer and playback
Blank screens and templates, drag/resize, layering, snapping, backgrounds, fonts, opacity, portrait/landscape. Clock, calendar, weather, video, photo, text, RSS, tasks, countdown, camera, website, smart home widgets. Independent video duration/end/offset/delay/volume/repeat, photo interval/shuffle. Reusable screens, multiple playlists, per-entry duration or video-end advance, reorder, repeat, transitions, daily/date schedules, independent display assignments. Offline local playback and skip failed media.

## Storage and network
Browser-only administration after install. Auto-detect and mount USB HDD/SSD/thumb drives without formatting, persistent UUID, safe eject, auto-remount. Local files and SMB2/3 shares with protected credentials, browse media directly, multiple simultaneous sources, read-only default, reconnect and skip offline sources. Ethernet/Wi-Fi setup, scan, DHCP/static, DNS, hostname, failover, connectivity tests and rollback on bad configuration. Privileged operations through narrowly scoped service, never arbitrary shell.

## Other
Calendar integrations Google/Microsoft/iCal, local and supported external media, weather, RSS, Home Assistant, touchscreen apps. System health, undervoltage, backups/restores, updates, restart/shutdown. Setup wizard. Real screenshots and user-friendly installation guide.

## Acceptance gates
No simulated success in production. Test authentication, role enforcement, last admin protection, persistence, playlist timing, media path containment, network rollback, USB hotplug/remount, SMB reconnect, power-cycle kiosk recovery, Pi 4/5 performance and browser UI. Do not claim hardware validation without hardware results.
