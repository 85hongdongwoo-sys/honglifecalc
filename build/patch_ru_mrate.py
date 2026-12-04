"""Russian НДФЛ pages: mrate() (rate of the top bracket a yearly income reaches) used x<hi, so an income of exactly
2,4 / 5 / 20 / 50 млн ₽ got the next, higher rate. НК РФ ст. 224: 13% applies to a base that "не превышает 2,4 млн" (bounds
included). Changed to x<=hi (2026-12-04). Pages that call mrate(): /ru/programma-dolgosrochnyh-sberezhenij.html,
/ru/iis-3-vychet.html, /ru/kalkulyator-ndfl.html (others only define it). Idempotent — run at deploy after overlay.
Usage: python3 build/patch_ru_mrate.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = "function mrate(x){for(const [hi,r] of NB)if(x<hi)return r;return .22}"
NEW = "function mrate(x){for(const [hi,r] of NB)if(x<=hi)return r;return .22}"
n = 0
d = os.path.join(root, 'ru')
for dp, _, fs in os.walk(d):
    for f in fs:
        if f.endswith('.html'):
            p = os.path.join(dp, f)
            s = open(p, encoding='utf-8').read()
            if OLD in s:
                open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('ru mrate bound fixed', n)
