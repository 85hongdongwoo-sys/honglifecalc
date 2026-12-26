"""나라별 메인(/us/, /de/, /jp/ … 와 맨 앞 /)의 맨 아래 '전체 계산기' 긴 목록(section.hlu-all)을
분야별로 접고 펴는 카드(details)로 바꾼다 — 배포 때 실행 (2026-12-02).
이유: 휴대폰에서 링크만 수백 개(독일 약 690개, 화면 37,000px) 이어져 '링크 모음'처럼 보임.
링크는 HTML 안에 그대로 남아서 검색엔진은 계속 읽는다. 한국어(/ko/)는 patch_ko_hub.py 가 따로 처리.
Usage: python3 build/patch_hub_fold.py _site"""
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else '_site'
HUBS = ('us uk ca au nz ie sg za ng ph in ae en de at ch fr be es mx arg cl co pe it pt br nl se dk no pl ru tr '
        'vn id my jp tw hk zh hi ar eg').split()
CSS = ('<style id="hl-hub-fold">'
       '.hlu-all h2{margin-bottom:12px}'
       '.hf-wrap{display:grid;gap:8px}'
       'details.hf-fam{border:1px solid #E3E7EE;border-radius:14px;background:#fff;overflow:hidden}'
       'details.hf-fam>summary{list-style:none;display:flex;align-items:center;gap:10px;padding:12px 14px;cursor:pointer;font-weight:700;font-size:16px;color:#0F172A}'
       'details.hf-fam>summary::-webkit-details-marker{display:none}'
       'details.hf-fam>summary img{width:28px;height:28px;flex:none;margin:0}'
       'details.hf-fam>summary .hf-n{flex:1;min-width:0;overflow-wrap:anywhere}'
       'details.hf-fam>summary span{font-size:12px;font-weight:700;color:#4F46E5;background:#EEF2FF;border-radius:999px;padding:2px 9px}'
       'details.hf-fam>summary::after{content:"";width:8px;height:8px;border-right:2px solid #64748B;border-bottom:2px solid #64748B;transform:rotate(45deg);margin:0 4px 4px 2px;transition:transform .2s;flex:none}'
       'details.hf-fam[open]>summary::after{transform:rotate(-135deg);margin-bottom:-4px}'
       'details.hf-fam[open]>summary{border-bottom:1px solid #E3E7EE;background:#F8FAFC}'
       'details.hf-fam>ul{list-style:none;margin:0!important;padding:10px 12px 12px!important;display:grid!important;'
       'grid-template-columns:repeat(auto-fill,minmax(min(100%,220px),1fr))!important;gap:4px 12px!important}'
       'details.hf-fam>ul li{margin:0;padding:0}'
       'details.hf-fam>ul a{display:block;padding:6px 0;line-height:1.4;overflow-wrap:anywhere}'
       '</style>')
PAIR = re.compile(r'<h3>(.*?)</h3>\s*(<ul>.*?</ul>)', re.S)


def fold(m):
    head, ul = m.group(1), m.group(2)
    img = re.match(r'\s*(<img[^>]*>)', head)
    rest = head[img.end():] if img else head
    cnt = re.search(r'\s*(<span>[^<]*</span>)\s*$', rest)
    name = rest[:cnt.start()] if cnt else rest
    return ('<details class="hf-fam"><summary>' + (img.group(1) if img else '') +
            '<b class="hf-n">' + name.strip() + '</b>' + (cnt.group(1) if cnt else '<span>%d</span>' % ul.count('<li')) + '</summary>' + ul + '</details>')


n = 0
for d in ['.'] + HUBS:
    p = os.path.join(root, d, 'index.html')
    if not os.path.exists(p):
        continue
    s = open(p, encoding='utf-8').read()
    if 'id="hl-hub-fold"' in s:
        continue
    i = s.find('<section class="hlu-all"')
    if i < 0:
        continue
    e = s.find('</section>', i)
    blk = s[i:e]
    h2 = blk.find('</h2>')
    if h2 < 0:
        continue
    head, body = blk[:h2 + 5], blk[h2 + 5:]
    new, k = PAIR.subn(fold, body)
    if not k:
        continue
    s = s[:i] + head + '<div class="hf-wrap">' + new + '</div>' + s[e:]
    s = s.replace('</head>', CSS + '</head>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    n += 1

# 분야 페이지(/ko/health/, /en/math/ … 20곳)의 '전체 계산기' 목록도 같은 방식으로 접기
CATS = 'ai biz convert health home math money science sports tech'.split()
for lang in ('ko', 'en'):
    for c in CATS:
        p = os.path.join(root, lang, c, 'index.html')
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        if 'id="hl-hub-fold"' in s:
            continue
        m = re.search(r'<article class="card help"><h2>[^<]*</h2>', s)
        if not m:
            continue
        e = s.find('</article>', m.end())
        body = s[m.end():e]
        new, k = PAIR.subn(fold, body)
        if not k:
            continue
        s = s[:m.end()] + '<div class="hf-wrap">' + new + '</div>' + s[e:]
        s = s.replace('</head>', CSS.replace('.hlu-all ', '.help ') + '</head>', 1)
        open(p, 'w', encoding='utf-8').write(s)
        n += 1
print('hub fold pages:', n)
