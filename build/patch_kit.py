"""설정 창 표준(5가지 원칙) 도구를 페이지에 끼워 넣는다 — 2026-12-09 시작.
build/kit/pages.json: {"페이지 경로": "kit 파일"} — 해당 페이지의 기존 입력 폼과 결과칸(#out, #hl-steps)을 새 도구로 바꾼다.
여러 번 돌려도 같은 결과(이미 바꾼 페이지는 건너뜀)."""
import json, os, re, sys
root = sys.argv[1]
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kit")
pages = json.load(open(os.path.join(here, "pages.json"), encoding="utf-8"))
n = 0
for rel, kit in pages.items():
    p = os.path.join(root, rel.lstrip("/"))
    if not os.path.isfile(p):
        print("없음:", rel); continue
    s = open(p, encoding="utf-8").read()
    if 'id="sk"' in s or 'id="bw"' in s:
        continue
    tool = open(os.path.join(here, kit), encoding="utf-8").read()
    a = s.find('<form class="card" id="form"')
    hs = s.find('id="hl-steps"', a)
    b = s.find('</section>', hs) + len('</section>') if hs > 0 else -1
    if a < 0 or hs < 0:
        print("틀 못 찾음:", rel); continue
    class M: pass
    m = M(); m.start = lambda: a; m.end = lambda: b
    olds = [i for i in dict.fromkeys(re.findall(r'id="([^"]+)"', s[a:hs])) if i not in ("form", "out", "hl-steps")]
    ph = ''.join('<textarea id="%s"></textarea>' % i for i in olds)
    keep = '<form id="form" hidden onsubmit="return false">' + ph + '</form><div id="out" hidden></div></section><div id="hl-steps" hidden></div>'
    # 폼~결과칸 사이에 있던 다른 덧붙임(가이드 등)은 hl-steps 뒤로 보존
    mid = s[a:hs]
    extra = ''.join(re.findall(r'<(?:aside|div) class="hl-(?:guide|tip|note)[^"]*".*?</(?:aside|div)>', mid, re.S))
    keep += extra
    s = s[:m.start()] + tool + keep + s[m.end():]
    open(p, "w", encoding="utf-8").write(s); n += 1
print("kit pages:", n)
