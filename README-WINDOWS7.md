# Story Video Maker — Windows 7 32-bit local edition

This branch is designed for the user's Acer laptop: Windows 7 SP1 32-bit, 2 GB RAM, Python 3.7.9 32-bit, and FFmpeg. GitHub source checks use Node.js 16; local Windows 7 helpers retain Node.js 12.22.x compatibility because standalone Node.js 16 does not officially support Windows 7.

## Rendering architecture

Read [STORY_VIDEO_CHANGELOG_AND_GUARDRAILS.md](STORY_VIDEO_CHANGELOG_AND_GUARDRAILS.md) before changing this skill. It records the architecture, supported resolutions, hardware recommendation rules, preservation requirements and unverified items.

- The skill is installed globally by NexAgentAI from a complete folder or ZIP.
- When the skill is loaded for use, NexAgentAI materializes its supporting files in the current workspace at .nexagent/runtime-skills/story-video-maker/.
- Video frames are rendered locally by NexAgentAI's embedded Electron BrowserWindow through make_motion_video; no standalone Chrome/Edge is started.
- NexAgentAI's Electron 22 app embeds Node.js 16 internally. CI source syntax checks use Node.js 16. On Windows 7, the standalone helper CLI remains Node.js 12.22.x-compatible; do not force an unsupported Node.js 16 installation on this OS.
- Before asking for resolution, the agent runs video.py doctor to inspect OS/architecture, physical RAM, CPU, Python/Node runtimes, FFmpeg/FFprobe and disk space, then separately checks NexAgentAI's embedded Electron/Chromium architecture. It shows an English selection prompt with hardware-appropriate tiers: 240p (240x426), 360p (360x640), 480p (480x854), 540p (540x960), 720p HD (720x1280), 900p HD+ (900x1600), 1080p Full HD (1080x1920), and 1440p QHD (1440x2560). FPS: 12 through 540p, 10 at 720p, 8 at 900p and above. High tiers are offered only when measured hardware supports a cautious attempt; 1440p is experimental and high-memory/64-bit only. The selected dimensions apply to preview and every segment. One render at a time; each make_motion_video call is limited to 120 seconds. Longer projects are rendered in sequential segments and joined with FFmpeg only after the exact expected segment count is confirmed; the concat helper rejects gaps and unexpected segments.
- No Colab, NumPy, npm dependencies, Whisper model, ChromeDriver, Selenium, Puppeteer, or Playwright.

## Setup

Confirm node, python, ffmpeg, and ffprobe are on PATH, then run:

python .nexagent/runtime-skills/story-video-maker/tools/video.py doctor

No package installation is required.

## Commands

- python .../video.py new MyStory --script script.txt --voice voice.mp3
- python .../video.py time MyStory
- python .../video.py check MyStory
- Render each segment with NexAgentAI's make_motion_video tool (never run video.py render).
- python .../video.py concat MyStory --expected-segments N (N = ceil(total duration / 120 seconds))
- python .../video.py sound MyStory [--music music.mp3]
- python .../video.py verify MyStory --width SELECTED_WIDTH --height SELECTED_HEIGHT

The render, board, and still CLI commands are intentionally disabled because they used to launch an external Chrome process. Use the in-app renderer only.

## Limits

Two GB RAM is very limited. Close other programs, connect power, recommend 360x640/12 FPS, offer 480x854 only cautiously, and treat 540x960 as high-load. Use short sequential segments. Longer renders may be slow or fail from memory pressure. Never claim success unless the final MP4 is present and FFprobe confirms both audio and video streams.


## Verification status

- Repository/source wiring reviewed for the local in-app rendering flow.
- Automated execution and real Windows 7 32-bit / 2 GB RAM rendering have **not** been run in this development environment.
- Do not treat the new local pipeline as hardware-verified until `doctor`, a 5-second preview, a short full render, audio mux, and FFprobe verification succeed on the target laptop.
- No claim is made that long stories will render quickly or fit in available memory.
