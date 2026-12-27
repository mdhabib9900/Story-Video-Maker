"""Mux a rendered video with its voiceover using FFmpeg only (no NumPy)."""
import os
import subprocess


def mux(video, voice, output, music=None, music_gain=0.12):
    if not os.path.isfile(video):
        raise RuntimeError('Silent video not found: ' + str(video))
    if not os.path.isfile(voice):
        raise RuntimeError('Voiceover not found: ' + str(voice))
    cmd = ['ffmpeg', '-y', '-i', str(video), '-i', str(voice)]
    if music:
        if not os.path.isfile(music):
            raise RuntimeError('Background music not found: ' + str(music))
        gain = max(0.0, min(0.5, float(music_gain)))
        cmd += ['-stream_loop', '-1', '-i', str(music),
                '-filter_complex',
                '[1:a]aresample=48000,volume=1.0[voice];'
                '[2:a]aresample=48000,volume=' + str(gain) + '[music];'
                '[voice][music]amix=inputs=2:duration=first:dropout_transition=2,'
                'loudnorm=I=-16:TP=-1.5:LRA=11[a]',
                '-map', '0:v:0', '-map', '[a]']
    else:
        cmd += ['-map', '0:v:0', '-map', '1:a:0',
                '-af', 'aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11']
    cmd += ['-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k',
            '-shortest', '-movflags', '+faststart', str(output)]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       universal_newlines=True)
    if p.returncode:
        raise RuntimeError((p.stderr or p.stdout or 'FFmpeg audio mux failed.')[-2000:])
    if not os.path.isfile(output) or os.path.getsize(output) < 1024:
        raise RuntimeError('FFmpeg returned success but the final MP4 is missing or too small.')
    return output
