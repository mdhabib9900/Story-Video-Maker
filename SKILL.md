---
name: story-video-maker
description: Turn a finished story script plus its finished voiceover into a 2D cartoon story video with moving characters, places, speech bubbles, smooth camera, music and small sound effects. All heavy video processing runs in Google Colab cloud, not on the user's computer. Makes a vertical 9:16 video for Facebook first, then offers a 16:9 video for YouTube. Use when someone gives a script and a voiceover and wants a story video, wants a change in a video made with this skill, or wants to set this skill up.
---

# Story Video Maker — Cloud Rendering

Input: **a script and its voiceover**. Output: **a rendered MP4**.

**Important: render in the cloud, never on the user's computer.** The user's computer is only for receiving the script/voice files, preparing the lightweight project files, and uploading a ZIP to Google Colab. Timing analysis, browser drawing, storyboard generation, sound mixing, FFmpeg encoding, and video verification must run in Colab. Never run `doctor`, `time`, `check`, `board`, `sound`, `render`, or `verify` locally. Do not install Node, Chrome, FFmpeg, NumPy, or other heavy dependencies on the user's computer.

Talk to the user in their own language, short and plain. Run lightweight file preparation yourself when possible. Explain that Colab is the cloud computer and that the user may need to sign in to Google and start a free runtime. Never promise unlimited/free availability: Colab free sessions have quotas, idle timeouts and resource limits.

## What this skill does not do
It only makes videos. It does not write scripts, make voices, or make thumbnails, cover pictures, titles, descriptions or hashtags. If the user asks for one of these, say in one line that this skill only makes the video, and carry on.

## 1. Ask for both files first ⛔
Before any other work you need:
1. the **script** (pasted text, .txt, .md or .docx)
2. the **voiceover** of that script (mp3, wav, m4a)

If one is missing, ask for it and stop. Do not write a script yourself, do not record or generate a voice, and do not start drawing from the script alone. Suggested words: "ভিডিও বানাতে ২টা জিনিস লাগবে: স্ক্রিপ্ট আর ভয়েসওভার। ২টাই দেন।"

You may ask whether they want their page name as a small watermark. With no answer, leave it out. Never invent a name.

## 2. Prepare the project on the user's computer (lightweight only)
The project preparation step uses only Python's standard library and copies the supplied files. Do not run the local rendering pipeline.

    python tools/video.py new <folder> --script script.txt --voice voice.mp3

Write the scenes in `story.js` and any story-specific drawings in `extra.js`. Read `references/scene-guide.md` and `references/visual-rules.md` before writing. Keep every spoken word in the `say` fields, in order, unchanged. One row = one sentence or clause, about 2–6 seconds. The user’s laptop must not render preview images or video.

When the project is ready, create a ZIP containing the **contents** of the project folder (the ZIP should contain `story.js`, `extra.js`, script/voice files, etc.; avoid an extra enclosing folder if possible). Use the operating system's built-in ZIP feature; do not install an archiver. The ZIP contains the user's voice recording, so warn them to upload it only to their own Google account/Colab session and not to a public repository or public link.

## 3. Open the cloud notebook
Open this notebook in Google Colab:

https://colab.research.google.com/github/mdhabib9900/Story-Video-Maker/blob/main/cloud/Story_Video_Maker_Cloud.ipynb

The user signs in to Google and runs **only the first setup/upload code cell** (click that cell's play button). Do not use Runtime → Run all, because that would also start rendering before storyboard approval. Upload the project ZIP when prompted. The notebook clones this public skill repository into the Colab runtime, installs its dependencies in the cloud, extracts the project ZIP, then runs timing, checks and storyboard generation in the cloud. No video rendering work is performed on the user's computer.

The notebook displays storyboard pages before rendering. Ask the user to review them. If changes are needed, stop, revise the project, make a new ZIP, and rerun the first cell. Only after approval should the user run the second **Render and download** cell. Do not render before approval unless the user explicitly says to proceed without review.

## 4. Render and download in the cloud
After the storyboard is approved, run the notebook's **Render and download** cell. It runs sound mixing, MP4 rendering and verification on the Colab machine, then downloads `video_tall.mp4` to the user's computer. The laptop only receives the finished file.

If Colab disconnects or runs out of memory, explain the failure honestly. Suggest restarting the runtime and retrying; if the project is too long, render shorter sections rather than silently switching to local rendering.

## 5. Ask about YouTube ⛔
After the 9:16 video is delivered, ask: **"YouTube-এর জন্য 16:9 ভিডিওও বানাব?"**
- No: finished.
- Yes: rerun the cloud notebook with `SHAPE = "wide"` in its configuration cell, review the wide storyboard, then run the render cell to produce `video_wide.mp4` (1920×1080).
Never make the 16:9 version without a yes.

## Changes later
Update the project files locally (lightweight text edits only), ZIP the project again, and rerun the cloud notebook. Never rerender on the user's laptop.

## Rules
- Never put voice files, scripts, personal names, page names, passwords or keys in this public GitHub repository.
- Do not ask the user to create a GitHub token or paste credentials into the notebook.
- Do not save names, page names, passwords or keys except the watermark they explicitly requested.
- Tell the user honestly what is done, what was not checked and what went wrong.

## Visual quality gate — mandatory before every render

Read `references/character-scale-guide.md` together with the scene guide and visual rules before writing or changing `story.js`. The scale guide is the project's visual continuity bible.

Before rendering, create a compact **visual bible** in the project notes (or at the top of `story.js` as comments): character silhouettes, exact relative heights, body proportions, colours, recurring prop dimensions, ground line, and camera framing. Keep it consistent from the first scene to the last.

### Character and object scale consistency
- Use one fixed world scale for the entire story. Never resize a rabbit, fox, tree, grass patch, house, or recurring prop just to make a single frame look fuller.
- Use the scale guide's reference heights. Set the size once when an asset first appears; reuse the same `s` and design in every later row unless the story explicitly shows a believable change of distance or perspective.
- A camera zoom changes the whole scene uniformly. It must not change the fox-to-rabbit ratio or make grass suddenly taller.
- Keep feet/paws on the same ground plane. Objects behind the characters may be smaller only because they are farther away, and their depth position must make that clear.
- Do not use a large foreground grass clump to hide inconsistent character proportions. Grass is environmental detail, not a competing main character.

### Storyboard approval is a real quality-control stage
Generate and inspect storyboard frames from the beginning, middle, ending, and every scene transition. Reject and revise any board with:
- character size drift, changed face/body silhouette, changed fur/markings or colours;
- grass, trees, rocks, doors or other props at inconsistent scale;
- floating feet, buried bodies, clipping, accidental duplicates or overlapping faces;
- a camera crop that cuts off an important character or action;
- a scene that does not visually show the narrated action.

Do not render an unapproved storyboard just to save time. Fix the scene definitions first, regenerate the affected boards, then render.

### Animation quality
Use readable key poses and deliberate movement: anticipation, action, and settle. Keep the character's body proportions stable between poses. Prefer a few clean, visible actions over constant random movement. Every movement must have a clear start and end position; avoid sliding, jitter, sudden scale popping, and teleporting unless the story calls for it.

### Preserve the established look
Use the same clean 2D cartoon language throughout: consistent outline weight, shape language, light direction, colour palette, texture density, and background depth. Do not mix realistic assets with flat cartoon characters. Do not change art style between rows or render segments.

### Final visual QA
Before delivering MP4, inspect representative frames from every scene and compare recurring characters/props side by side. Confirm the scale ratios in the scale guide, continuity of appearance, clear staging, and that the action reads without relying on subtitles. If any check fails, revise and rerender the affected section. Never describe a video as visually verified unless the frames were actually inspected.

