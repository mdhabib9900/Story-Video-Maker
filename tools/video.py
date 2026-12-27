#!/usr/bin/env python3
"""Low-memory Story Video Maker helpers. Rendering is done by NexAgentAI make_motion_video."""
import argparse
import ctypes
import glob
import json
import os
import pathlib
import platform
import re
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
PLAIN = lambda s: re.sub(r'\s+', '', s)


def run(args, cwd=None):
    p = subprocess.run(args, cwd=str(cwd) if cwd else None,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       universal_newlines=True)
    if p.returncode:
        raise SystemExit((p.stderr or p.stdout or 'Command failed.')[-2000:])
    return p.stdout.strip()


def voice_of(project):
    files = []
    for pattern in ('voice.mp3', 'voice.wav', 'voice.m4a', 'voice.*'):
        files.extend(project.glob(pattern))
    files = [p for p in files if p.is_file()]
    if not files:
        raise SystemExit('Voiceover is missing from the project.')
    return sorted(set(files))[0]


def rows_of(project):
    story = project / 'story.js'
    code = ("const fs=require('fs'),vm=require('vm');"
            "const c={window:{}};vm.createContext(c);"
            "vm.runInContext(fs.readFileSync(process.argv[1],'utf8')+';window.__story=STORY',c);"
            "const s=c.window.__story;"
            "if(!s||!Array.isArray(s.rows))throw new Error('story.js must define STORY.rows');"
            "console.log(JSON.stringify({rows:s.rows.map(r=>r.say),lang:s.lang||'bn'}));")
    raw = run(['node', '-e', code, str(story)])
    data = json.loads(raw)
    if not data.get('rows'):
        raise SystemExit('story.js has no rows.')
    return data


def _windows_memory_gb():
    if os.name != 'nt':
        return None, None
    class MEMORYSTATUSEX(ctypes.Structure):
        _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong),
                    ('ullTotalPhys', ctypes.c_ulonglong), ('ullAvailPhys', ctypes.c_ulonglong),
                    ('ullTotalPageFile', ctypes.c_ulonglong), ('ullAvailPageFile', ctypes.c_ulonglong),
                    ('ullTotalVirtual', ctypes.c_ulonglong), ('ullAvailVirtual', ctypes.c_ulonglong),
                    ('ullAvailExtendedVirtual', ctypes.c_ulonglong)]
    status = MEMORYSTATUSEX()
    status.dwLength = ctypes.sizeof(status)
    try:
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
            return status.ullTotalPhys / (1024.0 ** 3), status.ullAvailPhys / (1024.0 ** 3)
    except Exception:
        pass
    return None, None


def doctor(_):
    print('Story Video Maker local helper + hardware check')
    print('OS:', platform.platform())
    os_arch = os.environ.get('PROCESSOR_ARCHITEW6432') or os.environ.get('PROCESSOR_ARCHITECTURE') or platform.machine() or 'unknown'
    print('OS architecture:', os_arch)
    print('Python process architecture:', '32-bit' if sys.maxsize <= 2 ** 32 else '64-bit')
    print('CPU:', platform.processor() or 'unknown')
    print('CPU logical cores:', os.cpu_count() or 'unknown')
    total_gb, free_gb = _windows_memory_gb()
    if total_gb is not None:
        print('Physical RAM: %.2f GB total; %.2f GB currently available' % (total_gb, free_gb))
    else:
        print('Physical RAM: unknown (Windows memory query unavailable)')
    try:
        disk = shutil.disk_usage(str(pathlib.Path.cwd()))
        print('Free disk space on workspace drive: %.2f GB' % (disk.free / (1024.0 ** 3)))
    except Exception:
        print('Free disk space: unknown')
    print('Python:', sys.version.split()[0], '32-bit' if sys.maxsize <= 2 ** 32 else '64-bit')
    if sys.version_info < (3, 7):
        raise SystemExit('Python 3.7 or newer is required; on this Win7 PC use Python 3.7.9 32-bit.')
    if not shutil.which('node'):
        raise SystemExit('Node.js helper runtime is missing. On Windows 7 use Node.js 12.22.x; use Node.js 16 only on a supported operating system.')
    node_version = run(['node', '--version'])
    try:
        node_arch = run(['node', '-p', 'process.arch'])
    except Exception:
        node_arch = 'unknown'
    print('Standalone Node:', node_version, '(' + node_arch + ')')
    print('Note: standalone Node architecture is NOT proof of NexAgentAI embedded Electron architecture.')
    for exe in ('ffmpeg', 'ffprobe'):
        if not shutil.which(exe):
            raise SystemExit(exe + ' is missing from PATH.')
        print(exe + ': found')
    print('No NumPy, npm packages, standalone Chrome, or cloud runtime is required.')
    print('Video rendering: NexAgentAI built-in make_motion_video tool (Electron BrowserWindow).')
    print('Supported portrait tiers: 240x426, 360x640, 480x854, 540x960, 720x1280, 900x1600, 1080x1920, 1440x2560.')
    print('Inspect NexAgentAI Environment metadata separately for embedded Electron/Chromium version and process architecture.')


def create_project(args):
    project = args.project
    if (project / 'story.js').exists():
        raise SystemExit(str(project) + ' already contains story.js; choose a new project folder.')
    if not args.script or not pathlib.Path(args.script).is_file():
        raise SystemExit('Finished script file is missing.')
    if not args.voice or not pathlib.Path(args.voice).is_file():
        raise SystemExit('Matching voiceover file is missing.')
    project.mkdir(parents=True, exist_ok=True)
    shutil.copy2(args.script, project / ('script' + pathlib.Path(args.script).suffix.lower()))
    shutil.copy2(args.voice, project / ('voice' + pathlib.Path(args.voice).suffix.lower()))
    if pathlib.Path(args.script).suffix.lower() not in ('.txt', '.md'):
        raise SystemExit('Use a .txt or .md script for automatic project creation.')
    text = pathlib.Path(args.script).read_text(encoding='utf-8-sig')
    sentences = [x.strip() for x in re.findall(r'[^।.!?…\n]+[।.!?…]*["”’)]*', text) if x.strip()]
    if not sentences:
        raise SystemExit('The script is empty.')
    rows = ',\n'.join('    { say: ' + json.dumps(x, ensure_ascii=False) + ' }' for x in sentences)
    story = ("const STORY = {\n"
             "  lang: 'bn',\n"
             "  seed: 73,\n"
             "  mark: '',\n"
             "  cast: {},\n"
             "  music: [{ row: 1, mood: 'warm' }],\n"
             "  rows: [\n" + rows + "\n  ],\n"
             "};\n")
    (project / 'story.js').write_text(story, encoding='utf-8')
    (project / 'extra.js').write_text('// Story-specific drawings: SETS.myPlace, PROPS.myProp, ITEMS.myItem.\n', encoding='utf-8')
    (project / 'timing.js').write_text('window.TIMING = null;\n', encoding='utf-8')
    print('Project created:', project)
    print('Next: write story.js scenes, then run the time and check steps.')


def timing(args):
    sys.path.insert(0, str(HERE))
    import align
    data = rows_of(args.project)
    script_file = next((p for p in args.project.glob('script.*') if p.suffix.lower() in ('.txt', '.md')), None)
    if script_file:
        expected = PLAIN(script_file.read_text(encoding='utf-8-sig'))
        actual = PLAIN(''.join(data['rows']))
        if expected != actual:
            print('WARNING: story.js spoken text does not exactly match the supplied script.')
    result = align.align(data['rows'], voice_of(args.project), data.get('lang', 'bn'), 'pauses')
    (args.project / 'timing.js').write_text('window.TIMING = ' + json.dumps(result, ensure_ascii=False) + ';\n', encoding='utf-8')
    print('Aligned', len(result['rows']), 'rows; voice duration', result['voice_seconds'], 'seconds.')
    print(result['how'])


def check(args):
    data = rows_of(args.project)
    timing_file = args.project / 'timing.js'
    if not timing_file.is_file():
        raise SystemExit('timing.js is missing. Run the time step first.')
    code = ("const fs=require('fs'),vm=require('vm');"
            "const c={window:{}};vm.createContext(c);"
            "vm.runInContext(fs.readFileSync(process.argv[1],'utf8')+';window.__story=STORY',c);"
            "vm.runInContext(fs.readFileSync(process.argv[2],'utf8'),c);"
            "const s=c.window.__story,t=c.window.TIMING;"
            "if(!t||!Array.isArray(t.rows)||t.rows.length!==s.rows.length)throw new Error('timing rows do not match story rows');"
            "if(!t.dur||!isFinite(t.dur))throw new Error('invalid timing duration');"
            "console.log(s.rows.length+' story rows; '+t.dur+' seconds; timing rows match');")
    print(run(['node', '-e', code, str(args.project / 'story.js'), str(timing_file)]))
    print('No browser was launched. Visual preview must use NexAgentAI make_motion_video.')


def concat(args):
    out = args.project / 'out'
    out.mkdir(parents=True, exist_ok=True)
    expected = args.expected_segments
    if expected is None or expected < 1 or expected > 999:
        raise SystemExit('Pass --expected-segments with the exact number of sequential render segments (1-999).')
    segments = sorted(glob.glob(str(out / 'segment-[0-9][0-9][0-9].mp4')))
    if not segments:
        raise SystemExit('No segment-NNN.mp4 files found in ' + str(out))
    found_ids = [int(pathlib.Path(p).stem.split('-')[1]) for p in segments]
    expected_ids = list(range(1, expected + 1))
    missing = [str(i).zfill(3) for i in expected_ids if i not in found_ids]
    extra = [str(i).zfill(3) for i in found_ids if i not in expected_ids]
    if missing or extra or len(found_ids) != expected:
        details = []
        if missing:
            details.append('missing: ' + ', '.join(missing))
        if extra:
            details.append('unexpected: ' + ', '.join(extra))
        raise SystemExit('Refusing to concatenate incomplete/out-of-range segments (' + '; '.join(details) + '). Expected exactly ' + str(expected) + ' segments.')
    list_file = out / 'segments.txt'
    lines = []
    for p in segments:
        name = pathlib.Path(p).name
        if "'" in name:
            raise SystemExit('Segment filename contains an unsupported apostrophe.')
        lines.append("file '" + name + "'")
    list_file.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    target = out / 'video_silent.mp4'
    run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', str(list_file),
         '-c', 'copy', '-movflags', '+faststart', str(target)], cwd=out)
    if not target.is_file() or target.stat().st_size < 1024:
        raise SystemExit('Segment concatenation did not create a valid MP4.')
    print('Joined', len(segments), 'segments:', target)


def sound(args):
    sys.path.insert(0, str(HERE))
    import sound
    video = args.project / 'out' / 'video_silent.mp4'
    voice = voice_of(args.project)
    output = args.project / 'out' / 'final.mp4'
    music = pathlib.Path(args.music) if args.music else None
    result = sound.mux(video, voice, output, music, args.music_gain)
    print('Final video:', result)


def verify(args):
    target = args.project / 'out' / 'final.mp4'
    if not target.is_file():
        raise SystemExit('Final MP4 not found: ' + str(target))
    if args.width is None or args.height is None:
        raise SystemExit('Pass --width and --height with the exact user-selected output dimensions.')
    if args.width < 2 or args.height < 2 or args.width % 2 or args.height % 2:
        raise SystemExit('Expected width and height must be positive even numbers.')
    raw = run(['ffprobe', '-v', 'error', '-show_entries',
               'stream=codec_type,width,height,duration:format=duration',
               '-of', 'json', str(target)])
    data = json.loads(raw)
    streams = data.get('streams', [])
    video = next((x for x in streams if x.get('codec_type') == 'video'), None)
    audio = next((x for x in streams if x.get('codec_type') == 'audio'), None)
    if not video:
        raise SystemExit('Final file has no video stream.')
    if not audio:
        raise SystemExit('Final file has no audio stream.')
    actual = (int(video.get('width') or 0), int(video.get('height') or 0))
    expected = (args.width, args.height)
    if actual != expected:
        raise SystemExit('Final MP4 dimensions mismatch: expected %sx%s, got %sx%s.' %
                         (expected[0], expected[1], actual[0], actual[1]))
    print('Verified:', target)
    print('Video:', video.get('width'), 'x', video.get('height'), 'duration', video.get('duration', '?'))
    print('Audio duration:', audio.get('duration', '?'))
    print('File size:', target.stat().st_size, 'bytes')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('step', choices=['doctor', 'new', 'time', 'check', 'concat', 'sound', 'verify', 'render', 'board', 'still'])
    ap.add_argument('project', nargs='?', type=lambda p: pathlib.Path(p).expanduser().resolve())
    ap.add_argument('--script')
    ap.add_argument('--voice')
    ap.add_argument('--method', choices=['pauses'], default='pauses')
    ap.add_argument('--music')
    ap.add_argument('--music-gain', type=float, default=0.12)
    ap.add_argument('--expected-segments', type=int)
    ap.add_argument('--width', type=int)
    ap.add_argument('--height', type=int)
    args = ap.parse_args()
    if args.step == 'doctor':
        doctor(args)
        return
    if not args.project:
        raise SystemExit('Name the project folder.')
    if args.step == 'new':
        create_project(args)
    elif args.step == 'time':
        timing(args)
    elif args.step == 'check':
        check(args)
    elif args.step == 'concat':
        concat(args)
    elif args.step == 'sound':
        sound(args)
    elif args.step == 'verify':
        verify(args)
    else:
        raise SystemExit('This command never launches a browser. Use NexAgentAI make_motion_video for preview/rendering; direct render/board/still are intentionally disabled.')


if __name__ == '__main__':
    main()
