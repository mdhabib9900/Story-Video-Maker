# Story Video Maker — Windows 7 32-bit

This branch targets Node.js 12.22.12 (32-bit), Python 3.7.9 (32-bit), and low-memory local rendering.

## Before setup
Install compatible versions of Node.js, Python, Chrome/Chromium, and FFmpeg yourself. The Windows 7-era browser/runtime downloads are legacy and may be unsupported or unsafe for general web browsing. Use the browser only for this local renderer if possible.

Run `setup-win7-32bit.bat` from the repository root, then:
```bat
python tools/video.py doctor
```

The default render profile is low-memory: 540x960 vertical (or 960x540 wide), 12 FPS, one render worker, one FFmpeg thread, ultrafast encoding. A 2 GB machine may still render slowly or run out of memory on long or complex stories.

See `SKILL.md` for the full workflow. This branch is experimental until tested end-to-end on a real Windows 7 32-bit computer.
