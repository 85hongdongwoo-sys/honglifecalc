#!/usr/bin/env python3
"""scenes.py → overlay/assets/mv/<이름>.mp4 + .webp, build/mv/meta.json (길이·크기).

사용: python3 build/mv/render.py [--preview] [이름 ...]
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'overlay', 'assets', 'mv')
TMP = os.environ.get('MV_TMP', '/tmp/mv')
# 이름 → 대표 장면(초)
POSTER = {'compound': 17, 'loan': 11, 'quadratic': 1.5, 'pythagoras': 17.5, 'unitcircle': 17.6,
          'normal': 9, 'derivative': 19.2, 'matrix': 7.8, 'monty': 19.5}
MAX_MP4, MAX_WEBP = 600_000, 40_000


def sh(*a):
    subprocess.run(a, check=True, stdout=subprocess.DEVNULL)


def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))


def main():
    pre = '--preview' in sys.argv
    names = [a for a in sys.argv[1:] if not a.startswith('-')] or list(POSTER)
    mp = os.path.join(HERE, 'meta.json')
    meta = json.load(open(mp)) if os.path.exists(mp) else {}
    os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
    for n in names:
        res, fps = ('640,360', '6') if pre else ('1280,720', '30')
        md = os.path.join(TMP, 'p' if pre else 'f')
        os.environ['MV_NAME'] = n
        sh('manim', 'render', '-r', res, '--fps', fps, '--media_dir', md, '--disable_caching', '-v', 'ERROR',
           '--progress_bar', 'none', '-o', n + '.mp4', os.path.join(HERE, 'scenes.py'), n)
        src = subprocess.check_output(['find', md + '/videos', '-name', n + '.mp4', '-not', '-path', '*partial*'], text=True).split()[0]
        d = dur(src)
        if pre:
            step = d / 24
            sh('ffmpeg', '-y', '-v', 'error', '-i', src, '-vf', f'fps=1/{step:.4f},scale=480:-1,tile=4x6:padding=4', '-frames:v', '1', f'{TMP}/{n}.png')
            print(n, round(d, 2), 's preview'); continue
        o = os.path.join(OUT, n)
        for crf in (20, 23, 26, 29, 32):
            sh('ffmpeg', '-y', '-v', 'error', '-i', src, '-an', '-c:v', 'libx264', '-preset', 'veryslow', '-crf', str(crf),
               '-pix_fmt', 'yuv420p', '-r', '30', '-movflags', '+faststart', '-map_metadata', '-1', o + '.mp4')
            if os.path.getsize(o + '.mp4') <= MAX_MP4: break
        else:
            raise SystemExit(n + ': too big')
        for q in (88, 78, 68, 55):
            sh('ffmpeg', '-y', '-v', 'error', '-ss', str(POSTER[n]), '-i', src, '-frames:v', '1', '-vf', 'scale=640:360:flags=lanczos',
               '-c:v', 'libwebp', '-quality', str(q), o + '.webp')
            if os.path.getsize(o + '.webp') <= MAX_WEBP: break
        meta[n] = {'dur': round(d, 2), 'mp4': os.path.getsize(o + '.mp4'), 'webp': os.path.getsize(o + '.webp'), 'crf': crf}
        json.dump(meta, open(mp, 'w'), indent=1, sort_keys=True)
        print(n, meta[n])


if __name__ == '__main__':
    main()
