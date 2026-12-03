# ARM64 SD card engineering preview

This is an experimental image pipeline, not an approved release. It uses the official pi-gen Bookworm ARM64 Lite stages, installs MGBoard and enables systemd services for the loopback server and HDMI Wayland kiosk. No remote access or SSH is enabled. The existing application has no authentication and must not be exposed to the network. First-boot web wizard, remote management, network setup and external storage configuration are not implemented. The default display may show an empty playlist. This image is intended for developer boot testing, not end-user acceptance.

Run the ARM64 SD card preview image GitHub Actions workflow. A successful job uploads an image and SHA256SUMS. Verify the checksum before using Raspberry Pi Imager > Use custom. Flashing erases the selected SD card. Use a spare card. Pi 4 and Pi 5 hardware startup and kiosk operation must be verified separately; successful image construction alone does not prove bootability.

The native preview installer is pi/install-preview.sh, intended only for a dedicated Raspberry Pi OS Lite development device. No production credentials are included by MGBoard. The base OS first-boot account setup remains subject to pi-gen defaults. The final release must support secure browser setup before remote administration is enabled.
