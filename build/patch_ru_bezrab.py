"""Пособие по безработице (RU): на /ru/benefits/ стояла вилка «От 1 884 до 16 066 ₽ в месяц», которой нет в официальных
источниках. С 01.02.2026: минимум 1 863 ₽, максимум 15 886 ₽ (первые 3 мес.; ст. 44 закона № 565-ФЗ × коэффициент 1,056 –
постановление Правительства от 23.01.2026 № 30; администрация г. Киров Калужской обл., 10.02.2026). 2026-12-09.
Pages: /ru/benefits/index.html (карточка + JSON-данные, 2 места). /ru/posobie-po-bezrabotice.html заменяет overlay.
Idempotent. Usage: python3 build/patch_ru_bezrab.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
FIX = [('От 1 884 до 16 066 ₽ в месяц', 'От 1 863 до 15 886 ₽ в месяц')]
n = 0
for d, _, fs in os.walk(os.path.join(root, 'ru')):
    for f in fs:
        if f.endswith('.html'):
            p = os.path.join(d, f); s = open(p, encoding='utf-8').read(); t = s
            for a, b in FIX:
                t = t.replace(a, b)
            if t != s:
                open(p, 'w', encoding='utf-8').write(t); n += 1
print('ru unemployment range fixed', n)
