---
name: story-video-maker
description: "[OPT-IN] Create 2D cartoon story videos locally on Windows 7 32-bit through NexAgentAI's built-in browser; use only when enabled and the user explicitly asks for this skill."
---

# Story Video Maker — NexAgentAI local-render edition

**Opt-in only.** Use this skill only when story-video-maker is enabled in NexAgentAI Settings AND the user explicitly asks to use Story-Video-Maker / this skill. If either condition is false, ignore this skill and follow NexAgentAI's normal video-generation behavior. Never hijack an ordinary video request. Before editing or operating this skill, read STORY_VIDEO_CHANGELOG_AND_GUARDRAILS.md and preserve the documented working architecture.

Input: a finished story script and its matching voiceover. Before offering resolution choices, inspect the actual computer/runtime specifications (see "Hardware-aware resolution selection" below). Then show the user an ENGLISH resolution-selection prompt, wait for their explicit choice, and only then create render pages or start a preview. Offer only choices that the detected renderer can accept; explain risks and never silently change the selected resolution. Portrait choices supported by this branch: 240p (240x426), 360p (360x640), 480p (480x854), 540p (540x960), 720p HD (720x1280), 900p HD+ (900x1600), 1080p Full HD (1080x1920), and 1440p QHD (1440x2560). Landscape uses the same selected tier with width/height swapped. Recommend based on measured RAM, OS/process architecture, available memory, CPU, and actual runtime/tool availability—not on a fixed laptop assumption. Output: a locally rendered MP4 at exactly the selected resolution.

## Hardware and runtime contract

Target computer: Windows 7 SP1 32-bit, 2 GB RAM.

- Rendering MUST use NexAgentAI's own embedded Electron BrowserWindow through the make_motion_video tool. NexAgentAI's Electron 22 app embeds Node.js 16 for this in-app runtime.
- Node.js 16 is the required source-check/runtime version in GitHub CI and is embedded in NexAgentAI's Electron 22 renderer.
- Windows 7 is not an officially supported platform for standalone Node.js 16. To avoid breaking the user's Windows 7 32-bit laptop, keep the lightweight command-line helpers compatible with Node.js 12.22.x 32-bit there; on a supported OS, Node.js 16 may run the same helpers. Python 3.7.9 32-bit remains the helper Python runtime. Helpers do not launch a browser.
- FFmpeg and FFprobe must be available on PATH.
- No standalone Chrome/Edge, Selenium, ChromeDriver, Puppeteer, Playwright, NumPy, Whisper model, npm install, or cloud service is required.
- Never use Google Colab or upload the script, voice, or project to a cloud renderer.
- Use one render at a time, one BrowserWindow and one FFmpeg process. Supported portrait tiers and FPS: 240p 240x426 @12; 360p 360x640 @12; 480p 480x854 @12; 540p 540x960 @12; 720p 720x1280 @10; 900p 900x1600 @8; 1080p 1080x1920 @8; 1440p 1440x2560 @8. Landscape swaps width and height. The renderer accepts 6/8/10/12/15/24/30/60 FPS and dimensions up to 2560 pixels per axis. It rejects unsupported FPS, out-of-range dimensions, and odd dimensions; it must never silently clamp or round the user's selection. Choose the FPS associated with the selected tier unless the user explicitly asks otherwise. Keep other apps closed and connect the laptop to power.
- make_motion_video renders at most 120 seconds per call. Split longer videos into sequential segments of at most 120 seconds, then concatenate them with FFmpeg. Do not run segments in parallel.
- This machine may render slowly. Shorten the story or render in smaller segments if memory becomes low. Never promise a fixed render time or claim a render succeeded until the MP4 exists and verifies.

## Required inputs

Require both:
1. Finished script (.txt or .md).
2. Matching voiceover (.mp3, .wav, or .m4a).

If either is missing, ask for it and stop. Do not invent a script or voiceover. Keep the original spoken words in order and unchanged.

## Skill files and project location

When this skill is loaded, NexAgentAI copies the complete global skill folder into the current workspace at:

.nexagent/runtime-skills/story-video-maker/

Read these files from that workspace-relative path:
- references/scene-guide.md
- references/visual-rules.md
- engine/draw.js, engine/people.js, engine/props.js, engine/sets.js, engine/stage.js
- templates/render.html

Create the video project as a direct child folder of the opened workspace, for example MyStory. Keep all user script/audio/output files inside that project folder.

The global installed skill remains in NexAgentAI's user-data skills folder. The workspace copy above is created only when the user enables/loads this skill; it is a working copy, not a second global installation.

## Hardware-aware resolution selection (must happen before asking the user)

1. Run the read-only diagnostics before presenting choices:
   python .nexagent/runtime-skills/story-video-maker/tools/video.py doctor
2. Record total/free physical RAM, OS version and bitness, CPU model/core count, Python bitness, standalone Node version/bitness, FFmpeg/FFprobe availability, and free disk space. Also inspect NexAgentAI's Environment/runtime metadata for the embedded Electron/Chromium version and process architecture. Do not assume the standalone Node architecture equals the embedded Electron architecture. If an item cannot be measured, mark it "unknown"; do not invent it.
3. Recommend conservatively:
   - 2 GB RAM or any 32-bit Windows/Electron process: recommend 360p; 480p may be offered as a cautious alternative only when enough free RAM is available. Do not recommend 900p/1080p/1440p.
   - 4 GB RAM with 64-bit OS and 64-bit Electron: recommend 480p/540p; 720p may be offered as a cautious option.
   - 8 GB RAM with 64-bit OS/Electron and at least 3 GB currently free: recommend 720p/900p; offer 1080p as a higher-load option.
   - 16 GB+ RAM with 64-bit OS/Electron and at least 6 GB currently free: recommend 1080p; offer 1440p QHD as experimental/high-load.
   - If RAM/architecture/runtime data is missing or contradictory, recommend only 360p/480p until verified.
   These are conservative starting recommendations, not guarantees. CPU load, thermal limits, GPU/driver, project complexity, disk space and concurrent apps can still cause failure.
4. Present the available tiers in English, with a clear recommendation and measured reason. Example:
   ```text
   Choose your video resolution

   ( ) 240p — 240 × 426 — Very small file
   ( ) 360p — 360 × 640 — Low resource usage
   ( ) 480p — 480 × 854 — Standard
   ( ) 540p — 540 × 960 — Enhanced
   ( ) 720p HD — 720 × 1280 — High quality
   ( ) 900p HD+ — 900 × 1600 — Higher resource usage
   ( ) 1080p Full HD — 1080 × 1920 — Very high resource usage
   ( ) 1440p QHD — 1440 × 2560 — Experimental; requires high-memory 64-bit system

   Recommended for this computer: [tier] — [measured reason]
   Select one option to continue.
   ```
   Omit tiers that the measured machine/runtime should not attempt. Do not use Bengali labels in this selection prompt.
5. Wait for the user's selection. Do not create render pages, preview, or render until the user chooses. Never silently downgrade, upgrade, or change FPS/dimensions. If the chosen tier is risky, explain the risk and ask for confirmation before rendering.

## Step 1 — check the local tools

Run:
python .nexagent/runtime-skills/story-video-maker/tools/video.py doctor

The helper checks Python, OS/CPU/RAM/disk, Node, FFmpeg and FFprobe. It does not look for Chrome or NumPy. If FFmpeg/FFprobe is missing, report the exact missing executable; do not install unrelated browser packages.

## Step 2 — create the project

Run from the workspace root:
python .nexagent/runtime-skills/story-video-maker/tools/video.py new MyStory --script path\to\script.txt --voice path\to\voice.mp3

Use the actual workspace-relative input paths. The project creator copies the inputs and creates story.js, extra.js, and timing.js.

Read the two reference files before writing scenes. Build a coherent 2D cartoon story with consistent character designs, locations, props, camera framing, and motion. Keep one row per sentence or short clause, normally 2–6 seconds. Preserve every spoken word exactly and in order. Do not add narration that is absent from the supplied voiceover.

## Step 3 — align and validate

Run:
python .nexagent/runtime-skills/story-video-maker/tools/video.py time MyStory --method pauses

This uses FFmpeg silence detection and pure Python; it does not require NumPy or speech-recognition models.

Then run:
python .nexagent/runtime-skills/story-video-maker/tools/video.py check MyStory

Fix reported timing, cast, scene, and script mismatches before rendering. If the voice and script do not match, stop and tell the user rather than silently changing the script.

## Step 4 — prepare the in-app render page

Copy templates/render.html into MyStory/render-001.html. The template uses the workspace materialized engine path:
../.nexagent/runtime-skills/story-video-maker/engine/

It loads the engine scripts followed by the project's extra.js, story.js, timing.js, and stage.js. Keep that load order.

For each segment, create another copy of the render page and set:
- window.STORY_CONFIG.shape to tall (default) or wide only if requested.
- window.STORY_CONFIG.width and height to the exact selected output dimensions. For landscape, swap the selected portrait width and height.
- window.STORY_CONFIG.quality to low for 240p–540p, or full for 720p–1440p.
- window.STORY_OFFSET to the segment's start time in seconds.

Example: segment 1 offset 0; segment 2 offset 120; segment 3 offset 240. The page must expose window.__setTime(t); the supplied stage.js does this.

Do not use tools/render.mjs, video.py render, board, or still. Those legacy browser-driven commands are disabled. Do not launch Chrome/Edge or any external browser. Use NexAgentAI's make_motion_video tool for preview and final frames.

## Step 5 — preview, render and join

First make a short preview (about 3–5 seconds) with make_motion_video using the user's chosen output settings:
- path: MyStory/render-001.html
- duration_sec: 5
- fps: use the FPS assigned to the selected resolution tier
- width: the exact selected width
- height: the exact selected height
- out: MyStory/out/preview.mp4

Review the preview in NexAgentAI's Preview tab. Fix scene problems before the full render.

Get the total duration from MyStory/timing.js (window.TIMING.dur). Divide it into sequential chunks no longer than 120 seconds. Calculate the exact expected segment count as ceil(total_duration / 120). Before rendering, keep this count in the task context. For every chunk, create a render page with its correct STORY_OFFSET, then call make_motion_video once:
- path: the matching MyStory/render-NNN.html
- duration_sec: that chunk's exact duration
- fps: the FPS assigned to the selected resolution
- width: the exact selected width
- height: the exact selected height
- out: MyStory/out/segment-NNN.mp4

Wait for each call to finish and verify its output before starting the next segment. Never issue parallel render calls.

After every expected segment exists, run (replace N with the exact expected segment count):
python .nexagent/runtime-skills/story-video-maker/tools/video.py concat MyStory --expected-segments N

The helper refuses to join if any segment number from 001 through N is missing, or if unexpected extra segments exist. It joins the complete set into MyStory/out/video_silent.mp4 without re-encoding.

## Step 6 — add the voice and verify

Run:
python .nexagent/runtime-skills/story-video-maker/tools/video.py sound MyStory

This muxes the supplied voiceover into MyStory/out/final.mp4. An optional background music file can be passed with --music path\to\music.mp3; it is mixed quietly under the voice. Without a music file, preserve the voice only. No NumPy-based synthetic music/SFX step is used on this low-memory setup.

Then run:
python .nexagent/runtime-skills/story-video-maker/tools/video.py verify MyStory --width W --height H

Replace W and H with the exact selected output dimensions (swap them for landscape). Verification fails if the final MP4 dimensions differ, or if either audio or video stream is missing. Report the exact path only after verification.

## Failure handling

- If the built-in make_motion_video tool is unavailable, stop and report that NexAgentAI must be updated; never fall back to launching system Chrome.
- If the BrowserWindow crashes or memory is exhausted, stop the render, close other programs, and ask the user before retrying at a lower resolution or FPS. Do not lower quality or resolution silently.
- If FFmpeg exits non-zero, show the relevant error and do not claim an MP4 exists.
- If a segment is missing, do not concatenate.
- If the audio is shorter/longer than the rendered timeline, report the measured durations and ask before changing or trimming user audio.
- Never use Colab, upload private scripts/voice files, or write user assets into the GitHub repository.

## Rules

- Reply in the user's language.
- Narrate each meaningful step briefly.
- Never run parallel renders on a 2 GB machine.
- Keep outputs inside the opened workspace and project folder.
- State exactly what was verified and what remains unverified.


## Mandatory visual consistency gate

Before creating or changing story.js/extra.js, read `references/character-scale-guide.md`, this scene guide and `references/visual-rules.md`. Create a compact visual bible with each recurring character/object's exact dimensions, silhouette, colours, baseline and camera framing. Reuse the same asset and dimensions throughout the story.

Reject the storyboard if character proportions drift, grass or props change size unexpectedly, paws float, objects clip, faces are hidden, camera zoom changes only one asset, or the narrated action is not visually clear. Inspect beginning, middle, ending and every scene transition. Correct source scene definitions and regenerate before rendering.

Animation must use readable anticipation → action → settle poses. Keep body proportions stable between poses. Avoid sliding, jitter, sudden scale popping and teleporting unless explicitly required by the story. Preserve one consistent 2D cartoon style, outline weight, lighting direction, palette and background depth throughout all scenes and render segments.

Before delivering the MP4, inspect representative frames from every scene and compare recurring characters and props side by side. Never claim visual verification unless frames were actually inspected.
