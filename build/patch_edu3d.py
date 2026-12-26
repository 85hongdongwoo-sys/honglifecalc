#!/usr/bin/env python3
"""부피·행성·상자·주사위 계산기 12쪽(영어 7 + 한국어 5)에 「3D로 보기」 단추 스크립트 1줄을 붙인다 (2026-12-25).

- 단추: /assets/quake3d/edu3d-btn.js (build/quake3d 에서 만듦, 누를 때만 edu3d.js = three.js 3D 화면을 불러옴)
- 제목·설명·본문·구조화 자료는 건드리지 않음. </body> 앞에 script 태그 하나만 (다시 돌려도 한 번만).
사용: python3 build/patch_edu3d.py _site
"""
import hashlib, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else '_site'
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BTN = os.path.join(REPO, 'overlay', 'assets', 'quake3d', 'edu3d-btn.js')
# 쪽 → (3D 종류, 있어야 하는 입력 id)
PAGES = {
    'convert/volume-converter.html': ('tank', {'v', 'a'}),
    'convert/aquarium-volume-calculator.html': ('tank', {'l', 'w', 'h'}),
    'science/weight-on-other-planets-calculator.html': ('solar', {'w', 'pl'}),
    'science/age-on-other-planets-calculator.html': ('solar', {'bd', 'pl'}),
    'convert/volumetric-weight-calculator.html': ('box', {'l', 'w', 'h', 'd'}),
    'math/dice-roller-calculator.html': ('dice', {'nd'}),
    'math/dice-probability-calculator.html': ('dice', {'nn'}),
}
LANGS = ['en', 'ko']
# 물통(부피 바꾸기)·주사위는 다른 언어 쪽에도: 폴더 → <html lang> 앞부분 (2026-12-27)
MORE = {'jp': 'ja', 'zh': 'zh-hans', 'tw': 'zh-hant', 'ru': 'ru', 'hi': 'hi', 'ar': 'ar'}
MORE_REL = {'convert/volume-converter.html', 'math/dice-roller-calculator.html', 'math/dice-probability-calculator.html'}


def main():
    v = hashlib.sha256(open(BTN, 'rb').read()).hexdigest()[:10]
    done = 0
    for lang in LANGS + list(MORE):
        for rel, (kind, need) in PAGES.items():
            if lang in MORE and rel not in MORE_REL:
                continue
            p = os.path.join(ROOT, lang, rel)
            if not os.path.exists(p):
                continue
            s = open(p, encoding='utf-8').read()
            if 'edu3d-btn.js' in s:
                done += 1; continue
            hl = re.search(r'<html[^>]*\blang="([^"]+)"', s)
            if not hl or not hl.group(1).lower().startswith(MORE.get(lang, lang)):
                raise SystemExit('edu3d: unexpected lang in ' + p)
            ids = set(re.findall(r'<(?:input|select)[^>]*\bid="(\w+)"', s))
            if not need <= ids or 'id="out"' not in s:
                raise SystemExit('edu3d: inputs not found in ' + p)
            i = s.rfind('</body>')
            if i < 0:
                raise SystemExit('edu3d: no </body> in ' + p)
            s = s[:i] + '<script src="/assets/quake3d/edu3d-btn.js?v=%s" data-e3="%s" defer></script>' % (v, kind) + s[i:]
            open(p, 'w', encoding='utf-8').write(s)
            done += 1
    print('edu3d: %d pages' % done)
    if done < 30:
        raise SystemExit('edu3d: expected 30 pages')


if __name__ == '__main__':
    main()
