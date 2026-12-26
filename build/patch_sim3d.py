#!/usr/bin/env python3
"""물리·모양·천문·도형 계산기 56쪽에 움직이는 「3D로 보기」 단추 스크립트 1줄을 붙인다 (2026-12-25).

- 단추: /assets/quake3d/sim3d-btn.js (build/quake3d 에서 만듦, 누를 때만 sim3d.js·sim3d-phys.js 를 불러옴)
- 제목·설명·본문·구조화 자료는 건드리지 않음. </body> 앞에 script 태그 하나만 (다시 돌려도 한 번만).
- 상자 싣기는 한국어 쪽이 없어 영어만.
사용: python3 build/patch_sim3d.py _site   (patch_edu3d.py 다음, patch_minify.py 앞)
"""
import hashlib, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else '_site'
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BTN = os.path.join(REPO, 'overlay', 'assets', 'quake3d', 'sim3d-btn.js')
# 쪽 → (3D 종류, 있어야 하는 입력 id)
PAGES = {
    'convert/pallet-container-loading-calculator.html': ('pack', {'a', 'b', 'c'}),
    'science/projectile-motion-calculator.html': ('projectile', {'v', 'th', 'h0', 'gg'}),
    'science/inclined-plane-calculator.html': ('incline', {'m', 'mu', 'th'}),
    'science/friction-calculator.html': ('incline', {'m', 'mu', 'th'}),
    'science/elastic-collision-calculator.html': ('collision', {'m1', 'u1', 'm2', 'u2', 'e'}),
    'science/pendulum-calculator.html': ('pendulum', {'l', 'th', 'gg'}),
    'science/hookes-law-spring-calculator.html': ('spring', {'k', 'x', 'm'}),
    'science/buoyancy-calculator.html': ('buoyancy', {'V', 'rho', 'm'}),
    'home/stair-calculator.html': ('stair', {'H', 'tgo', 'mx'}),
    'home/roof-pitch-area-calculator.html': ('roof', {'fp', 'fw', 'pt', 'ov'}),
    'science/moon-phase-calculator.html': ('moon', {'y', 'mo', 'dd'}),
    'science/geostationary-orbit-calculator.html': ('geo', {'M', 'T', 'R'}),
    'home/spiral-staircase-calculator.html': ('spiral', {'fh', 'sd', 'cd', 'ang', 'tt'}),
    'math/cylinder-calculator.html': ('cylinder', {'r', 'h'}),
    'math/cone-calculator.html': ('cone', {'r', 'r2', 'h'}),
    'math/sphere-calculator.html': ('sphere', {'r'}),
    'math/pyramid-calculator.html': ('pyramid', {'a', 'b', 'h'}),
    'math/torus-calculator.html': ('torus', {'R', 'r'}),
}
# 한국어·영어 밖의 언어까지 붙이는 것: 폴더 → <html lang> 앞부분
MORE = {'cylinder': {'jp': 'ja', 'zh': 'zh-hans', 'tw': 'zh-hant', 'ru': 'ru', 'hi': 'hi', 'nl': 'nl', 'ar': 'ar'}}
MORE['cone'] = MORE['sphere'] = MORE['cylinder']
LANGS = ['en', 'ko']
EXPECT = 56


def main():
    v = hashlib.sha256(open(BTN, 'rb').read()).hexdigest()[:10]
    done = 0
    for lang in LANGS + sorted({l for m in MORE.values() for l in m}):
        for rel, (kind, need) in PAGES.items():
            if lang not in LANGS and lang not in MORE.get(kind, {}):
                continue
            p = os.path.join(ROOT, lang, rel)
            if not os.path.exists(p):
                continue
            s = open(p, encoding='utf-8').read()
            if 'sim3d-btn.js' in s:
                done += 1; continue
            hl = re.search(r'<html[^>]*\blang="([^"]+)"', s)
            if not hl or not hl.group(1).lower().startswith(MORE.get(kind, {}).get(lang, lang)):
                raise SystemExit('sim3d: unexpected lang in ' + p)
            ids = set(re.findall(r'<(?:input|select)[^>]*\bid="(\w+)"', s))
            if not need <= ids or 'id="out"' not in s:
                raise SystemExit('sim3d: inputs not found in ' + p)
            i = s.rfind('</body>')
            if i < 0:
                raise SystemExit('sim3d: no </body> in ' + p)
            s = s[:i] + '<script src="/assets/quake3d/sim3d-btn.js?v=%s" data-s3="%s" defer></script>' % (v, kind) + s[i:]
            open(p, 'w', encoding='utf-8').write(s)
            done += 1
    print('sim3d: %d pages' % done)
    if done < EXPECT:
        raise SystemExit('sim3d: expected %d pages' % EXPECT)


if __name__ == '__main__':
    main()
