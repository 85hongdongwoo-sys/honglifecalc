#!/usr/bin/env python3
"""세계 시간·시차 쪽 16개(8개 언어 × 시차 계산·시간대 변환)에 「낮밤 지구본」 단추 스크립트 1줄을 붙인다.

- 단추 스크립트: /assets/quake3d/timeglobe-btn.<언어>.js (build/quake3d 에서 만듦, 누를 때만 quake3d.js 를 불러옴)
- 제목·설명·본문·구조화 자료는 건드리지 않음. </body> 앞에 script 태그 하나만 넣음 (다시 돌려도 한 번만).
- 시차 계산 쪽은 도시 이름이 쪽에 없으므로, 같은 폴더의 시간대 변환 쪽 도시 목록(Z, 같은 언어)에서 이름을 가져와 data-names 로 넣음.
사용: python3 build/patch_timeglobe.py _site
"""
import hashlib, html, json, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else '_site'
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSET = os.path.join(REPO, 'overlay', 'assets', 'quake3d')
# 폴더 → (html lang, 단추 파일 언어)
FOLDERS = {'en': ('en', 'en'), 'ko': ('ko', 'ko'), 'ru': ('ru', 'ru'), 'tw': ('zh-Hant', 'tw'), 'jp': ('ja', 'ja'),
           'hi': ('hi', 'hi'), 'zh': ('zh-Hans', 'zh'), 'ar': ('ar', 'ar')}
PAGES = ['home/time-difference-calculator.html', 'convert/time-zone-converter.html']
# timeglobe-btn.js 의 도시 표(CO)와 같은 순서여야 함
TZ = ['Asia/Seoul', 'Asia/Tokyo', 'Asia/Shanghai', 'Asia/Taipei', 'Asia/Hong_Kong', 'Asia/Singapore', 'Asia/Bangkok', 'Asia/Ho_Chi_Minh',
      'Asia/Jakarta', 'Asia/Manila', 'Asia/Kolkata', 'Asia/Dubai', 'Asia/Riyadh', 'Europe/Istanbul', 'Europe/Moscow', 'Africa/Cairo',
      'Africa/Johannesburg', 'Africa/Lagos', 'Europe/London', 'Europe/Paris', 'Europe/Berlin', 'Europe/Madrid', 'Europe/Rome', 'Europe/Amsterdam',
      'Europe/Warsaw', 'Europe/Stockholm', 'America/New_York', 'America/Chicago', 'America/Denver', 'America/Los_Angeles', 'America/Toronto',
      'America/Vancouver', 'America/Mexico_City', 'America/Sao_Paulo', 'America/Argentina/Buenos_Aires', 'America/Bogota', 'America/Santiago',
      'Pacific/Honolulu', 'Australia/Sydney', 'Australia/Perth', 'Pacific/Auckland', 'UTC']


def ver(lk):
    return hashlib.sha256(open(os.path.join(ASSET, 'timeglobe-btn.%s.js' % lk), 'rb').read()).hexdigest()[:10]


def zone_names(folder):
    """같은 폴더 시간대 변환 쪽의 도시 목록 (TZ 순서)."""
    p = os.path.join(ROOT, folder, 'convert', 'time-zone-converter.html')
    s = open(p, encoding='utf-8').read()
    m = re.search(r'const Z=(\[\[.*?\]\]);', s)
    if m:
        z = json.loads(m.group(1))
    else:  # 고르기 목록에서
        sel = re.search(r'<select id="z">(.*?)</select>', s, re.S).group(1)
        z = [[a, html.unescape(b)] for a, b in re.findall(r'<option value="([^"]+)"[^>]*>(.*?)</option>', sel)]
    if [x[0] for x in z] != TZ:
        raise SystemExit('timeglobe: %s city list changed — update TZ/CO tables' % folder)
    names = [x[1] for x in z]
    if any('|' in n for n in names):
        raise SystemExit('timeglobe: bad name in ' + folder)
    return names


def main():
    done = 0
    for folder, (lang, lk) in FOLDERS.items():
        tag0 = '<script src="/assets/quake3d/timeglobe-btn.%s.js?v=%s" data-tg defer' % (lk, ver(lk))
        for rel in PAGES:
            p = os.path.join(ROOT, folder, rel)
            if not os.path.exists(p):
                print('timeglobe: missing', p); continue
            s = open(p, encoding='utf-8').read()
            if 'timeglobe-btn.' in s:
                done += 1; continue
            hl = re.search(r'<html[^>]*\blang="([^"]+)"', s)
            if not hl or not hl.group(1).lower().startswith(lang.lower()):
                raise SystemExit('timeglobe: unexpected lang %s in %s' % (hl and hl.group(1), p))
            ids = set(re.findall(r'<(?:input|select)[^>]*\bid="(\w+)"', s))
            need = {'z1', 'z2'} if rel.startswith('home/') else {'z', 'dt'}
            if not need <= ids or 'id="out"' not in s:
                raise SystemExit('timeglobe: inputs not found in ' + p)
            tag = tag0
            if rel.startswith('home/'):
                tag += ' data-names="%s"' % html.escape('|'.join(zone_names(folder)), quote=True)
            tag += '></script>'
            i = s.rfind('</body>')
            if i < 0:
                raise SystemExit('timeglobe: no </body> in ' + p)
            s = s[:i] + tag + s[i:]
            open(p, 'w', encoding='utf-8').write(s)
            done += 1
    print('timeglobe: %d pages' % done)
    if done != 16:
        raise SystemExit('timeglobe: expected 16 pages')


if __name__ == '__main__':
    main()
