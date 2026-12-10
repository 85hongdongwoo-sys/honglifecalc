"""도구 별점 + 나만 보는 의견 위젯(hl-rate.js)을 계산기 페이지에 넣는다 — 2026-12-10.
서버는 Cloudflare Worker hl-rate (85hongdongwoo-sys.github.io/build/worker/hl-rate.js)."""
import os, sys, shutil
site = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(site, "assets"), exist_ok=True)
shutil.copy(os.path.join(here, "ux", "hl-rate.js"), os.path.join(site, "assets", "hl-rate.js"))
TAG = '<script src="/assets/hl-rate.js?v=1" defer></script>'
n = 0
for dp, _, fs in os.walk(site):
    for f in fs:
        if not f.endswith(".html"):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding="utf-8", errors="ignore").read()
        if "hl-rate.js" in s or "</body>" not in s:
            continue
        if not any(k in s for k in ('id="out"', 'id="hl-steps"', 'id="bw"', 'id="sk"', 'id="tool"')):
            continue
        i = s.rfind("</body>")
        open(p, "w", encoding="utf-8").write(s[:i] + TAG + s[i:]); n += 1
print("hl-rate pages:", n)
