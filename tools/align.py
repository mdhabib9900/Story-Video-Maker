"""Low-memory voice/script timing using FFmpeg silence detection and Python's standard library.
No NumPy, Whisper model, network, or cloud service is required."""
import re
import subprocess
import unicodedata


def plain(value):
    return ''.join(ch for ch in unicodedata.normalize('NFC', str(value)).lower()
                   if unicodedata.category(ch)[0] in 'LMN')


def command(args):
    p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       universal_newlines=True)
    if p.returncode:
        raise RuntimeError((p.stderr or p.stdout or 'Command failed.')[-1600:])
    return p


def duration_of(path):
    p = command(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                 '-of', 'default=noprint_wrappers=1:nokey=1', str(path)])
    try:
        return max(0.1, float(p.stdout.strip()))
    except Exception:
        raise RuntimeError('FFprobe could not read the voiceover duration.')


def silence_gaps(path, duration, threshold='-38dB', min_silence='0.18'):
    p = subprocess.run(
        ['ffmpeg', '-hide_banner', '-i', str(path), '-af',
         'silencedetect=noise=' + threshold + ':d=' + min_silence,
         '-f', 'null', '-'],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
    if p.returncode:
        raise RuntimeError((p.stderr or 'FFmpeg silence detection failed.')[-1600:])
    gaps, pending = [], None
    for line in (p.stderr or '').splitlines():
        m = re.search(r'silence_start:\s*([0-9.]+)', line)
        if m:
            pending = float(m.group(1))
            continue
        m = re.search(r'silence_end:\s*([0-9.]+)', line)
        if m:
            end = float(m.group(1))
            start = 0.0 if pending is None else pending
            if end > start:
                gaps.append((max(0.0, start), min(duration, end)))
            pending = None
    if pending is not None and duration > pending:
        gaps.append((pending, duration))
    clean = []
    for a, b in sorted(gaps):
        a, b = max(0.0, a), min(duration, b)
        if b <= a:
            continue
        if clean and a <= clean[-1][1] + 0.03:
            clean[-1] = (clean[-1][0], max(clean[-1][1], b))
        else:
            clean.append((a, b))
    return clean


def active_spans(duration, gaps):
    spans, cursor = [], 0.0
    for a, b in gaps:
        if a > cursor:
            spans.append((cursor, a))
        cursor = max(cursor, b)
    if cursor < duration:
        spans.append((cursor, duration))
    spans = [(a, b) for a, b in spans if b - a > 0.025]
    return spans or [(0.0, duration)]


def align(rows, voice, lang='bn', method='pauses', tmp='.'):
    duration = duration_of(voice)
    gaps = silence_gaps(voice, duration)
    tokens = []
    for row_index, row in enumerate(rows):
        for word in str(row).split():
            if plain(word):
                tokens.append((word, row_index))
    if not tokens:
        raise RuntimeError('The story contains no spoken words to align.')
    spans = active_spans(duration, gaps)
    active_total = sum(b - a for a, b in spans)
    weights = [max(1, len(plain(w))) + (1.5 if re.search(r'[,;:]$', w) else 0)
               for w, _ in tokens]
    total_weight = float(sum(weights))
    cumulative = [0.0]
    for weight in weights:
        cumulative.append(cumulative[-1] + weight / total_weight * active_total)

    def at_active(q):
        q = max(0.0, min(active_total, q))
        for a, b in spans:
            length = b - a
            if q <= length:
                return a + q
            q -= length
        return spans[-1][1]

    word_rows = []
    for i, (word, row_index) in enumerate(tokens):
        start = at_active(cumulative[i])
        end = at_active(cumulative[i + 1])
        word_rows.append([word, round(start, 3), round(max(end, start + 0.04), 3), row_index])

    out = []
    for i in range(len(rows)):
        current = [w for w in word_rows if w[3] == i]
        if current:
            start, end = current[0][1], current[-1][2]
        else:
            start = out[-1]['e'] if out else 0.0
            end = start
        if i:
            near = [b for a, b in gaps if abs(b - start) < 0.55 and b > out[-1]['s'] + 0.15]
            if near:
                snapped = min(near, key=lambda x: abs(x - start))
                start = max(out[-1]['e'], snapped)
                if current:
                    current[0][1] = round(start, 3)
        out.append({'s': round(max(0.0, start), 3),
                    'e': round(max(start + 0.04, end), 3)})
    return {'dur': round(duration, 3), 'rows': out, 'words': word_rows,
            'how': 'FFmpeg silence detection (standard library; approximate timing)',
            'voice_seconds': round(duration, 2)}
