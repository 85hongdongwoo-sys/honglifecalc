"""Пособие по уходу за ребёнком до 1,5 лет (RU): минимум считался как МРОТ × 24 / 730 × 30,4 × 40 % = 10 831,27 ₽,
а официальный минимум с 01.02.2026 – 10 669,64 ₽ (СФР, буклет «Пособия гражданам, имеющим детей» 2026). 2026-12-09.
Pages: /ru/posobie-po-uhodu-za-rebenkom.html (+ original /ru/kalkulyator-dekretnyh.html, which the overlay already replaces).
Idempotent. Usage: python3 build/patch_ru_uhod_min.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
FIX = [("Math.max(MIND*30.4*.4,avg*30.4*.4)", "Math.max(10669.64,avg*30.4*.4)"),
       ("['Минимум (из МРОТ)',rub2(MIND*30.4*.4)]", "['Минимум (с 01.02.2026)','10 669,64 ₽']")]
n = 0
for d, _, fs in os.walk(os.path.join(root, 'ru')):
    for f in fs:
        if f.endswith('.html'):
            p = os.path.join(d, f); s = open(p, encoding='utf-8').read(); t = s
            for a, b in FIX:
                t = t.replace(a, b)
            if t != s:
                open(p, 'w', encoding='utf-8').write(t); n += 1
print('ru childcare minimum fixed', n)
