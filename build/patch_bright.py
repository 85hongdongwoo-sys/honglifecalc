"""계산기 사이트 로고를 도구 사이트와 같은 남색 'H'로 (2026-12-09).
색·배치는 한국판 디자인(hl-pro.css + hl-palette.js)을 그대로 쓰고, 로고 바탕색만 바꾼다. 여러 번 돌려도 같은 결과."""
import os, sys
site = sys.argv[1]
n = 0
for dp, _, fs in os.walk(site):
    for f in fs:
        if not f.endswith(".html"):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding="utf-8", errors="ignore").read()
        t = s.replace("box-shadow:0 0 0 1px rgba(201,162,78,.55);background:#1C3518}", "box-shadow:0 0 0 1px rgba(20,40,106,.15);background:#14286A}")
        if t != s:
            open(p, "w", encoding="utf-8").write(t); n += 1
print(f"logo: html {n}")
