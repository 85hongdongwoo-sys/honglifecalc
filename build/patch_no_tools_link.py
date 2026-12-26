"""계산기 사이트(honglifecalc.com)에서 홍라이프 도구(honglife.co.kr)로 가는 링크를 모두 없앤다 — 배포 때 실행 (2026-12-18, 사용자 지시: 두 사이트는 연결하지 않음).
- 한국어 바닥글 '엑셀 양식·PDF 변환… 홍라이프 도구에서' 줄(div.hl-xs) 삭제
- 띠 페이지 '한국어 출생연도 페이지' 목록 줄(li) 삭제, 평수 페이지 '홍라이프 도구의 ○평 ↔ ㎡ 변환' 카드 삭제
- 구조화 데이터 sameAs 의 honglife.co.kr 삭제
- 그 밖에 남은 <a href="https://honglife.co.kr…">글자</a> 는 링크만 풀고 글자는 남김
옛 주소 이동(도구 사이트 → 계산기 사이트 301/새로고침 이동)은 '링크'가 아니라 주소 이전이라 건드리지 않음.
Usage: python3 build/patch_no_tools_link.py _site"""
import os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
D = r'https?://(?:www\.)?honglife\.co\.kr'
RULES = [
    re.compile(r'<div class="hl-xs"[^>]*>(?:(?!</div>).)*?' + D + r'(?:(?!</div>).)*?</div>', re.S),
    re.compile(r'<section class="card"><div class="hc-x">(?:(?!</section>).)*?' + D + r'(?:(?!</section>).)*?</section>', re.S),
    re.compile(r'<li>(?:(?!</li>|<li>).)*?' + D + r'(?:(?!</li>|<li>).)*?</li>', re.S),
]
SAME = [(re.compile(r',\s*"sameAs"\s*:\s*\[\s*"' + D + r'/?"\s*\]'), ''),
        (re.compile(r'"' + D + r'/?"\s*,\s*'), ''), (re.compile(r',\s*"' + D + r'/?"'), '')]
# 이름만 남은 안내(링크는 이미 풀림)도 없앰 — 사용자 지시 2026-12-25 "연결이나 링크도 지워, 각자 별개로"
NAME = '홍라이프 도구'
NAME_CARD = re.compile(r'<section class="card">\s*<div class="hc-x"[^>]*>(?:(?!</section>).)*?' + NAME + r'(?:(?!</section>).)*?</section>\s*', re.S)
NAME_SENT = re.compile(r'(?<=[.>!?])\s*[^<>.!?]*' + NAME + r'[^<>.!?]*[.!?]')
TEXT = [('(honglife.co.kr)', ''), (' (honglife.co.kr)', ''), ('（honglife.co.kr）', '')]
UNWRAP = re.compile(r'<a\b[^>]*href="' + D + r'[^"]*"[^>]*>(.*?)</a>', re.S)
n = left = 0
for dp, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        try:
            s = open(p, encoding='utf-8').read()
        except Exception:
            continue
        if 'honglife.co.kr' not in s and NAME not in s:
            continue
        o = s
        for r in RULES:
            s = r.sub('', s)
        for r, b in SAME:
            s = r.sub(b, s)
        s = UNWRAP.sub(r'\1', s)
        for a, b in TEXT:
            s = s.replace(a, b)
        s = NAME_SENT.sub('', NAME_CARD.sub('', s))
        if s != o:
            open(p, 'w', encoding='utf-8').write(s); n += 1
        left += s.count(NAME) + len(re.findall(r'href="' + D, s))
print('tools-site links removed in pages:', n, '| links left:', left)
