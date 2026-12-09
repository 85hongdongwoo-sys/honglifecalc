"""계산기 사이트 밝은 디자인 (2026-12-09): 초록·풀밭을 빼고 한국판 구성 그대로 밝게, 로고는 도구 사이트와 같은 남색.
_site 안의 테마 CSS 끝에 밝은 덮어쓰기를 붙이고, HTML·매니페스트의 초록 색값을 바꾼다. 여러 번 돌려도 같은 결과."""
import os, sys, re
site = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
bright = open(os.path.join(here, "bright.css"), encoding="utf-8").read()
MARK = "/*hl:bright"
css_n = html_n = 0
for dp, _, fs in os.walk(site):
    for f in fs:
        p = os.path.join(dp, f)
        if f.endswith(".css") and f in ("hl-theme.css", "hl-theme-g.css", "hl-unify.css"):
            s = open(p, encoding="utf-8").read()
            if MARK not in s:
                open(p, "w", encoding="utf-8").write(s + bright); css_n += 1
        elif f.endswith((".html", ".webmanifest")):
            s = open(p, encoding="utf-8", errors="ignore").read()
            t = (s.replace('content="#244419"', 'content="#FFFFFF"')
                  .replace("background:#1C3518}", "background:#14286A}")
                  .replace("rgba(201,162,78,.55);background:#14286A", "rgba(20,40,106,.15);background:#14286A")
                  .replace('"theme_color":"#244419"', '"theme_color":"#FFFFFF"').replace('"theme_color": "#244419"', '"theme_color": "#FFFFFF"')
                  .replace('"background_color":"#2F5520"', '"background_color":"#F7F5F0"').replace('"background_color": "#2F5520"', '"background_color": "#F7F5F0"')
                  .replace("#2F5520", "#2A2620").replace("#244419", "#15130F"))
            if t != s:
                open(p, "w", encoding="utf-8").write(t); html_n += 1
print(f"bright: css {css_n}, html/manifest {html_n}")
