---
name: story-video-maker
description: Create 2D cartoon story videos from a finished script and voiceover on an older Windows 7 32-bit computer using Node.js 12 and low-memory rendering.
---

# Story Video Maker — Windows 7 / Node.js 12 Edition

Input: a finished story script and its matching voiceover. Output: MP4.

This edition is designed for older computers, including Windows 7 32-bit and 2 GB RAM. It uses Node.js 12, Python 3.7 (32-bit), a compatible Chrome/Chromium browser, FFmpeg, one rendering worker, 12 FPS and a 540x960 (vertical) or 960x540 (wide) working canvas by default. The laptop will do the rendering, so long videos may take a long time. Never claim that the machine can render quickly or that every project will fit in 2 GB RAM.

## What this skill does not do
It makes the cartoon video only. It does not write the story script, generate voiceovers, thumbnails, cover images, titles, descriptions or hashtags.

## 1. Ask for both input files
Require:
1. Finished script (.txt or .md preferred; .docx is not supported by the basic project creator).
2. Matching voiceover (.mp3, .wav or .m4a).

If either is missing, ask for it and stop. Do not invent a script or voice.

## 2. Check the computer once
Supported baseline:
- Windows 7 SP1, 32-bit.
- Node.js 12.22.12 (32-bit).
- Python 3.7.9 (32-bit).
- Google Chrome 109 (last Windows 7 compatible Chrome) or a compatible Chromium build.
- FFmpeg and FFprobe available on PATH.
- At least 2 GB RAM; close other programs before rendering.

Install Node dependencies from the repository root:
```bat
npm install --production
```

Install Python dependency:
```bat
py -3.7-32 -m pip install -r requirements-win7-py37.txt
```
If the Python launcher does not support -3.7-32, use the exact 32-bit Python executable:
```bat
python -m pip install numpy==1.19.5
```

Do not upgrade Node or Python to a version that no longer supports Windows 7. Do not install large speech-to-text models on this computer. Optional speech recognition is not required; timing can use pauses in the voiceover.

## 3. Create a project (lightweight)
Use:
```bat
python tools/video.py new MyStory --script script.txt --voice voice.mp3
```
The project creator copies the inputs and creates story.js, extra.js and timing.js. Write the scenes in story.js and story-specific drawings in extra.js. Read references/scene-guide.md and references/visual-rules.md first. Keep every spoken word in say fields in the original order and unchanged. Use one row per sentence or short clause, usually 2–6 seconds.

The ZIP/Colab path is not used by this edition. Keep all project files on the computer.

## 4. Time, check and storyboard
Run one command at a time:
```bat
python tools/video.py time MyStory --method pauses
python tools/video.py check MyStory
python tools/video.py board MyStory
```
Open the generated board images under MyStory\out and review them before rendering. If a command fails, stop and fix the reported issue; do not continue blindly.

## 5. Render using low-memory defaults
Close browsers and other applications first. Connect the laptop to power. Run:
```bat
python tools/video.py sound MyStory
python tools/video.py render MyStory --shape tall
python tools/video.py verify MyStory --shape tall
```
The renderer defaults to 12 FPS, a low-resolution canvas, one job, one FFmpeg thread and ultrafast encoding. It may take a long time. Do not run multiple render jobs at once.

For a higher-quality render only if the user explicitly requests it and the computer has enough memory:
```bat
set STORY_QUALITY=full
set STORY_FPS=24
python tools/video.py render MyStory --shape tall --jobs 1
```
This can fail or become extremely slow on 2 GB RAM. Afterward, remove the environment variables with `set STORY_QUALITY=` and `set STORY_FPS=`.

Output: MyStory\out\video_tall.mp4. Wide output is optional and must only be made if the user asks:
```bat
python tools/video.py render MyStory --shape wide --jobs 1
python tools/video.py verify MyStory --shape wide
```

## 6. Troubleshooting and honesty
- "Cannot find package ws": from repository root run npm install --production.
- "Chrome not found": install/use a Windows 7-compatible Chrome/Chromium and set CHROME_PATH to its chrome.exe if needed.
- "ffmpeg not found": install a Windows 7-compatible FFmpeg build and add its bin folder to PATH.
- Out of memory / Chrome closes: restart the computer, close other applications, render shorter story sections; never silently switch to cloud.
- If a dependency cannot be installed on 32-bit Windows 7, report the exact blocker. Do not claim compatibility is verified.

## Safety and privacy
Never put scripts, voice files, personal names, page names, passwords or keys in the public GitHub repository. Voice recordings may contain private information; keep them local unless the user explicitly chooses another destination.

## Rules
- Talk to the user in their language, simply.
- Do not run the render pipeline before the script and voiceover are supplied.
- Never run parallel renders on a low-memory machine.
- Tell the user what has been tested and what remains unverified.
