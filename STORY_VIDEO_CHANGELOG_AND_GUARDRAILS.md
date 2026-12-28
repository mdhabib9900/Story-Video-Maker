# Story Video Maker — Change Ledger & AI Guardrails

This file is the durable hand-off for any AI agent that edits or operates this skill. Read it together with `SKILL.md` before making changes.

## Current architecture (preserve this)

- The skill is opt-in: use it only when it is enabled in NexAgentAI and the user explicitly requests it.
- Rendering is local, inside NexAgentAI's built-in Electron `BrowserWindow`, through `make_motion_video`.
- Do not use Google Colab, cloud rendering, system Chrome/Edge, Selenium, ChromeDriver, Puppeteer, Playwright, or a helper script that launches an external browser.
- NexAgentAI materializes the complete global skill into the active workspace at `.nexagent/runtime-skills/story-video-maker/`. Do not create a second project-local skill installation.
- Keep the engine load order and deterministic `window.__setTime(t)` contract. Segment pages must set the correct `STORY_OFFSET`.
- The Python helpers perform project creation, timing, validation, concatenation, audio muxing and verification. Rendering itself is performed by NexAgentAI's in-app tool.
- Use one BrowserWindow and one FFmpeg process at a time. Render segments sequentially, each no longer than 120 seconds per `make_motion_video` call.
- No NumPy, Whisper model, npm dependency, external browser, or cloud service is required by the low-spec workflow.
- Preserve original script wording and voiceover order. Never fabricate, silently trim, or rewrite the user's spoken content.

## Changes recorded on the local-render branch

Branch: `compat/node12-low-spec`

| Area | Change | Required preservation |
|---|---|---|
| Skill routing | Explicit opt-in Story Video Maker workflow | Generic video requests must not be hijacked |
| Renderer | In-app Electron BrowserWindow | Never launch system Chrome/Edge |
| Stage engine | Deterministic time setter and segment offsets | Keep `window.__setTime(t)` and `STORY_OFFSET` working |
| Resolution | Configurable width/height and quality | Preview and every segment must use the exact chosen dimensions |
| Helpers | Python standard library, FFmpeg/FFprobe, Node helper | Do not add NumPy or heavy local dependencies |
| Memory strategy | One render at a time; sequential chunks up to 120s | Never parallelize render segments |
| Output | FFmpeg concat, voice mux, final FFprobe verification | Never report success before file and streams verify |

## Supported output tiers

Portrait dimensions; landscape swaps width and height.

| Label | Dimensions | FPS | Notes |
|---|---:|---:|---|
| 240p | 240 × 426 | 12 | Very small / fallback |
| 360p | 360 × 640 | 12 | Lowest practical load |
| 480p | 480 × 854 | 12 | Standard |
| 540p | 540 × 960 | 12 | Enhanced |
| 720p HD | 720 × 1280 | 10 | High load |
| 900p HD+ | 900 × 1600 | 8 | Higher load |
| 1080p Full HD | 1080 × 1920 | 8 | Very high load |
| 1440p QHD | 1440 × 2560 | 8 | Experimental; high-memory 64-bit system only |

The NexAgentAI renderer must accept 6, 8, 10, 12, 15, 24, 30 and 60 FPS, and dimensions up to 2560 pixels on either axis. Do not add a tier unless the renderer, stage canvas, frame capture and FFmpeg path all support it. A label is not proof that a machine can render it.

## Hardware inspection before resolution suggestions

Run the read-only diagnostic:

```bat
python .nexagent/runtime-skills/story-video-maker/tools/video.py doctor
```

Use the output to inspect:
- OS version and OS architecture;
- total and currently available physical RAM;
- CPU model and logical core count;
- Python version and bitness;
- standalone Node version and architecture;
- FFmpeg and FFprobe availability;
- free disk space on the workspace drive.

Separately inspect NexAgentAI's actual Environment/runtime metadata for its embedded Electron/Chromium version and process architecture. **Never infer embedded Electron architecture from standalone Node architecture.** Mark unavailable values as unknown; never guess.

Conservative recommendation guide:
- 2 GB RAM or any 32-bit Windows/Electron process: recommend 360p; at most offer 480p as a cautious alternative when available RAM permits. Do not recommend 900p, 1080p or 1440p.
- 4 GB RAM with 64-bit OS and Electron: recommend 480p/540p; 720p is optional and high-load.
- 8 GB RAM, 64-bit OS/Electron and at least 3 GB currently free: recommend 720p/900p; offer 1080p as high-load.
- 16 GB+ RAM, 64-bit OS/Electron and at least 6 GB currently free: recommend 1080p; offer 1440p as experimental.
- If specs are unknown or contradictory: recommend only 360p/480p until verified.

These are cautious starting points, not guarantees. Account for CPU, GPU/driver, thermal state, project complexity, free disk space and other running applications. Never promise render speed.

## English resolution selection example

Use English labels even when the conversation is in Bangla. Show only tiers appropriate for the measured machine.

```text
Choose your video resolution

( ) 240p — 240 × 426 — Very small file
( ) 360p — 360 × 640 — Low resource usage
( ) 480p — 480 × 854 — Standard
( ) 540p — 540 × 960 — Enhanced
( ) 720p HD — 720 × 1280 — High quality
( ) 900p HD+ — 900 × 1600 — Higher resource usage
( ) 1080p Full HD — 1080 × 1920 — Very high resource usage
( ) 1440p QHD — 1440 × 2560 — Experimental; high-memory 64-bit system only

Recommended for this computer: [tier] — [measured reason]
Select one option to continue.
```

Wait for the user's choice before generating render pages, previewing, or rendering. Never silently change resolution or FPS. If the selected tier is unsafe for the measured machine, explain the risk and request confirmation; do not silently downgrade.

## Required workflow and safety checks

1. Confirm skill enabled + explicit user request.
2. Read this file and `SKILL.md`.
3. Confirm script and matching voiceover exist.
4. Run hardware/tool diagnostics and inspect embedded Electron runtime metadata.
5. Recommend supported tiers and ask in English; wait for selection.
6. Create project, align timing and run project validation.
7. Render a short preview at the exact chosen dimensions/FPS.
8. Render sequential segments, verify each segment, concatenate, mux voice and run final FFprobe verification.
9. Report exact output path and measured verification. State anything not tested.

Never overwrite user source assets, delete project content, upload private scripts/audio, or write user assets into this GitHub repository.

## Verification status

- Source-level workflow and repository wiring were reviewed and updated.
- The new hardware diagnostic and high-resolution path require execution tests.
- A real Windows 7 32-bit / 2 GB RAM render has **not** been verified here.
- Do not claim that 720p, 900p, 1080p or 1440p works on the user's laptop until a real short preview and final output are verified there.
- Automated tests/builds and actual hardware rendering must be reported separately.

## Mandatory instructions for future AI agents

- Read this file before touching the skill.
- Preserve all working behavior above. Do not refactor or replace the local-render architecture merely for convenience.
- Before changing a previously working feature, explain the reason and impact; obtain user approval if behavior, compatibility, data, or output may change.
- Make focused edits only. Keep helper scripts compatible with Node 12 on Windows 7; use Node 16 for GitHub CI and NexAgentAI's embedded Electron runtime. Standalone Node 16 is not an officially supported Windows 7 runtime.
- Add tests for every renderer limit or routing change. Run tests and inspect the changed files after editing.
- Update this file with each change, its exact commit, status (PASS / FAIL / PARTIAL / UNVERIFIED), evidence, and remaining risks.
- Never describe a source edit as a successful hardware test.

## Latest source-change ledger (2026-12-28)

- `SKILL.md` — hardware-aware inspection, English resolution selection, 8 supported tiers, mandatory guardrail-file reading. Commits: `eaeb44e2a80970bb078d8b462e204f6be21b8ea1`, `78df6bd0dad53a629ca9a5350a9de92d6344c708`.
- `tools/video.py` — read-only diagnostics for Windows OS architecture (separate from Python process bitness), physical RAM, CPU, Python, Node architecture, FFmpeg/FFprobe and workspace-drive free space. Commits: `2fb33fb84e39da7006df4947c08bfa11248bed80`, `07e39350506230642b6a56ca8f0f1e335a3cf0ae`.
- `engine/stage.js` — stage canvas minimum lowered to 240 pixels so 240p portrait width is not silently enlarged. Commit: `d669b3fa2be7b07752b32239a7a81f4480872744`.
- `README-WINDOWS7.md` — documents hardware-aware options and this guardrail file. Commit: `7e5af09bf715a8ae81a410200a8a3203174bfde1`.
- This ledger was first added in commit `cf584d23378cb8d656253a956d622cf8d1f14036`.

Status: **PARTIAL / UNVERIFIED**. Source edits are committed and source consistency was reviewed. Automated tests, the actual NexAgentAI build, and real laptop rendering have not been run. The 1440p tier is experimental and must not be recommended on low-memory or 32-bit systems.


## Follow-up fixes (2026-12-28)

- `.github/workflows/compatibility-checks.yml` — source syntax validation now uses Node.js 16.20.2 for both `tools/render.mjs` and browser-side `engine/stage.js`; Python helper compilation remains on Python 3.7 x86. Commit: `30aae4bdc3b4b96013994162ae36d349726bdece`.
- `tools/video.py` — concatenation now requires the exact expected segment count and refuses missing, extra, or out-of-range segment numbers. Final verification now requires the selected width/height and fails on a mismatch. Commit: `a2447d4da7fb2aeb93944b5d9441a66001ec49da`.
- `SKILL.md` and `README-WINDOWS7.md` — workflow documents expected segment count and exact-dimension verification; clarifies Node 16 CI versus Windows 7 standalone helper compatibility. Commits: `1910c590f6838d6b36e69085dc37da7c6e9d0c8d`, `bd71d4008145065b965c91a1fc64008dff93a89d`, ``cee5fc4bfc19050dd6a29212c54dc0a109a42664``.

Status: **SOURCE CHANGES COMMITTED / EXECUTION UNVERIFIED**. GitHub Actions were not run by request. Local Windows 7 hardware rendering was not performed. Segment completeness is fully checked when the caller supplies the correct expected count; the skill now computes it as ceil(total duration / 120 seconds).

- `tools/video.py` — doctor now explicitly directs Windows 7 users to Node.js 12.22.x and limits standalone Node.js 16 to supported operating systems. Commit: `7a24ea1e4057449046db3ded6ec50b8c56db8fbb`.
- Source-level inspection confirmed the updated helper arguments and skill instructions are consistent. GitHub Actions were not run; Python execution and a real laptop render remain unverified.


## Visual scale and continuity upgrade — 2026-12-28

- Added `references/character-scale-guide.md` with fixed world-unit proportions for rabbit, fox, grass, trees and recurring props.
- Updated `SKILL.md`, `references/scene-guide.md` and `references/visual-rules.md` with mandatory visual-bible, reusable-asset, consistent-baseline, uniform-camera-zoom and storyboard pass/fail requirements.
- Preserved this branch's opt-in local NexAgentAI BrowserWindow rendering architecture, Windows 7 helper compatibility and Node.js 12.22.x helper support. No Colab/cloud rendering instructions were imported.
- Status: source changes committed; actual MP4 visual comparison and Windows 7 runtime rendering remain unverified.
