"""머리글 언어 칩(.brandbar .langs) 완전히 숨기기 — 배포 때 실행 (2026-12-18 사용자 요청).
나라 선택 목록(patch_topbar.py의 '나라' 버튼)이 칩의 링크를 읽어 '이 계산기 다른 언어로'에 보여 주므로
HTML의 nav 자체는 남기고 화면에서만 숨긴다(링크는 그대로 → 검색엔진·나라 목록이 계속 사용).
- HTML: <nav class="langs"...> → class에 hl-langs-moved 추가 + style="display:none!important"
  (hl-pro.css의 'html:not(#hlpro) body .brandbar .langs{display:flex!important}'보다 인라인 !important가 이김,
   JS가 늦게 오거나 서비스워커가 옛 app.js를 줘도 칩이 잠깐도 보이지 않음)
- CSS: hl-unify.css 끝에 같은 규칙을 높은 우선순위로 한 번 더
Usage: python3 build/patch_langs_hide.py _site"""
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else '_site'
pat = re.compile(r'<nav class="langs"([^>]*)>')
n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding='utf-8').read()
        if '<nav class="langs"' not in s:
            continue
        t = pat.sub(lambda m: '<nav class="langs hl-langs-moved"' + m.group(1) + ' style="display:none!important">', s)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t)
            n += 1
css = os.path.join(root, 'assets', 'hl-unify.css')
MARK = '/* hl-langs-hide v1 */'
if os.path.isfile(css):
    c = open(css, encoding='utf-8').read()
    if MARK not in c:
        c += ('\n' + MARK + '\nhtml:not(#hlpro) body .brandbar .langs.hl-langs-moved,'
              'html:not(#hlpro) body .brandbar>.in>.langs.hl-langs-moved{display:none!important}\n')
        open(css, 'w', encoding='utf-8').write(c)
print('langs hidden in', n, 'pages')
