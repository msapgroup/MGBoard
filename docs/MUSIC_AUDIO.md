# MGBoard — Music & Audio

Add Music & Audio to the browser Control Center and a draggable Now Playing block to the existing screen designer. Preserve approved charcoal/teal design and MGBoard branding, with Powered By: MSAPGROUP LLC linking directly to https://msapgroupllc.com. No promotional pricing labels.

## Native audio
- Play MP3, FLAC, WAV, AAC, OGG and other supported codecs from local storage, automatically mounted external HDD/SSD, USB thumb drives and SMB shares. Browse folders, create playlists, scan metadata/artwork, shuffle, repeat, queue, seek, skip, pause, stop and adjust volume. Support authorized internet radio streams.
- Run a persistent audio engine on Raspberry Pi OS Lite ARM64 independent of screen rotation and administrator login. Support continuous background playback or screen-specific audio, scheduled playlists, optional resume after reboot, and offline local playback. Recover from missing storage and failed tracks without interrupting display playback.
- Configurable video audio policy: pause background music and resume afterward, duck volume, mute video or mix both. Handle overlapping videos and screen transitions without leaving audio playing unexpectedly.
- Select HDMI, USB audio, Bluetooth speakers (pair/connect through browser), and analog audio on supported Pi models. Device detection, test sound, per-display audio settings and reconnection. No terminal configuration for normal operation.
- Now Playing widget: track, artist, album artwork, progress and optional controls. Administrator manages sources, settings and schedules. Viewer remains read-only by default. Registered displays use scoped device authorization.

## External providers
Spotify and Pandora are optional integrations, not guaranteed native playback. Validate current provider terms, official API/SDK access, account/subscription requirements, ARM64 Chromium/DRM compatibility and playback restrictions. Do not bypass DRM, extract streams, use unauthorized APIs, synchronize Spotify with visuals or advertise unsupported playback. Offer official player links or authorized independent playback/control where permitted. Provider credentials must be protected; external subscriptions remain separate from MGBoard. Do not expose integration as working until tested.

## Acceptance and documentation
Test native audio on Pi 4/5, HDMI/USB/Bluetooth output, USB hotplug, SMB reconnect, volume, queue, schedules, background playback across screen changes, video audio conflicts, logout and reboot recovery. Verify permissions server-side. Capture actual working Music & Audio, music folder selection, audio output, playlist/schedule and Now Playing screenshots with realistic sample data. Explain each workflow in README; distinguish provider limitations from implemented support. Include native audio dependencies in both ready-to-flash OS image and native installer. No claims of successful hardware/provider tests without evidence.
