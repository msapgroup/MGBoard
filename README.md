# MGBoard

Professional digital signage and display management. Your screen. Your content. Your control.

Powered By: [MSAPGROUP LLC](https://msapgroupllc.com)

## Development preview (not a production release)

Python 3.10+; no third-party Python dependencies for this initial preview. Clone this repository, open a terminal in its root, and run:

```sh
python3 mgboard/server.py
```

Open http://127.0.0.1:8080 on the same computer. Choose Business or Home, select a template, rename the scene, set its duration, check Include in Rotation, and Save Draft. Publish to Display when ready. Open the separate display page at http://127.0.0.1:8080/display. Draft changes do not alter published configuration; the player checks for updates at scene boundaries. The SQLite database is stored under data/ (or MGBOARD_DB).

## Tests

```sh
python3 -m unittest discover -s tests -v
python3 -m compileall -q mgboard
node --check web/app.js
node --check web/player.js
```

GitHub Actions runs these checks on pushes and pull requests. A workflow definition does not imply tests passed; inspect Actions for results.

## Current limitations

This is a loopback-only engineering preview, not a secured multi-user service. Do not expose it to a network or enter private patient/customer data. Text, clock and selected local photos/videos render; other blocks remain placeholders. Full media playback features, drag-and-drop layout editing, custom templates, cloud storage, queue management, accounts, concurrent editing, complete backup/restore, native installation and Pi hardware verification are pending. No flashable image is available yet. The approved full requirements are in docs/ and layout definitions in templates/builtin.json.

## Local media testing

Create a media folder in the repository root (or set MGBOARD_MEDIA to a dedicated folder). Add JPG, PNG, WebP, GIF, MP4 or WebM files. On a scene with photo or video blocks, choose **Choose Photos & Videos**, browse folders and check individual files for each block. Save Draft and Publish to Display. Photos rotate using template timing; videos play muted to meet browser autoplay rules. Codec support depends on browser. No uploads, audio control, cloud access or arbitrary filesystem browsing yet. Use only a dedicated non-sensitive media folder. This remains a loopback-only preview.
