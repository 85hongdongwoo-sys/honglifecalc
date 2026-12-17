"""나라별 메인(/us/, /de/, /jp/ …)을 한국어 메인(/ko/)과 같은 디자인으로 맞춘다 — 배포 때 실행 (2026-12-18).
1) 분야 타일: 한국어 메인처럼 정사각형(그림 위, 이름 아래) — patch_ko_hub.py 의 타일 CSS 와 같음
2) 머리글: 로고 밑줄 없애기, 로고 옆 '🇩🇪 Stand 2026' 줄은 숨김(나라 선택 버튼에 국기·이름이 있음) → 휴대폰에서 머리글이 두 줄로 안 깨짐
3) '다른 나라' 작은 타일 그림을 Q&A 그림 → 지구본 그림(/assets/art/ic-globe.svg)
4) 소개 글의 낡은 계산기 개수("Seven free calculators", "Fünf kostenlose Rechner" 등) → 개수 없는 문장
Usage: python3 build/patch_hub_unify.py _site"""
import os, sys

root = sys.argv[1] if len(sys.argv) > 1 else '_site'
HUBS = ('us uk ca au nz ie sg za ng ph in ae en de at ch fr be es mx arg cl co it pt br nl se dk no pl ru tr '
        'vn id my jp tw zh hi ar eg').split()
CSS = ('<style id="hl-hub-unify">'
       'html body .hl-home .hlh-tiles{display:grid!important;grid-template-columns:repeat(auto-fill,minmax(92px,1fr))!important;gap:8px!important}'
       'html body .hl-home .hlh-tiles .hlh-tile{display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important;gap:4px!important;min-height:104px!important;padding:10px 4px!important;text-align:center!important;box-sizing:border-box}'
       'html body .hl-home .hlh-tiles .hlh-tile img{width:42px!important;height:42px!important;margin:0 0 2px!important;grid-row:auto!important}'
       'html body .hl-home .hlh-tiles .hlh-tile b{font-size:13px!important;line-height:1.45!important;padding:1px 0 2px;text-align:center!important;word-break:keep-all;overflow-wrap:anywhere;display:block;overflow:visible;max-width:100%;align-self:center!important}'
       'html body .hl-home .hlh-tiles .hlh-tile span{font-size:11.5px!important;line-height:1.35!important;align-self:center!important;text-align:center!important}'
       '@media (max-width:420px){html body .hl-home .hlh-tiles{grid-template-columns:repeat(3,minmax(0,1fr))!important}}'
       'html body .brand .in .logo,html body .brandbar .in .logo{text-decoration:none!important}'
       'html body .brand .in .flag{display:none!important}'
       '</style>')
FIX = [('Seven free calculators built on', 'Free calculators built on'),
       ('Six free calculators built on', 'Free calculators built on'),
       ('Four free calculators built on', 'Free calculators built on'),
       ('Fünf kostenlose Rechner mit', 'Kostenlose Rechner mit')]
n = 0
for cc in HUBS:
    p = os.path.join(root, cc, 'index.html')
    if not os.path.exists(p):
        continue
    h = open(p, encoding='utf-8').read()
    if 'id="hl-hub-unify"' in h or 'class="hl-home"' not in h:
        continue
    h = h.replace('</head>', CSS + '</head>', 1)
    i = h.find('href="/#countries"')
    if i > 0:
        j = h.find('ic-qa.svg', i, i + 300)
        if j > 0:
            h = h[:j] + 'ic-globe.svg' + h[j + len('ic-qa.svg'):]
    for a, b in FIX:
        h = h.replace('<p class="hlu-sub">' + a, '<p class="hlu-sub">' + b)
    open(p, 'w', encoding='utf-8').write(h)
    n += 1
print('hub unify pages:', n)
