"""/ru/programma-dolgosrochnyh-sberezhenij.html (ПДС): налоговый вычет считался как взнос × ставка верхней ступени НДФЛ
(mrate(доход)). Если вычет захватывает две ступени (например, доход 2,6 млн ₽ и взнос 400 000 ₽), возврат выходил завышенным
(60 000 ₽ вместо 56 000 ₽). НК РФ ст. 224 п. 1 (шкала 13/15/18/20/22 %) и ст. 210 п. 3: вычет уменьшает основную налоговую базу,
поэтому возврат = НДФЛ(доход) − НДФЛ(доход − вычет). Та же ошибка исправлена в /ru/iis-3-vychet.html (build/pages/ru_iis3_vychet.py).
Idempotent, run at deploy after overlay (2026-12-13). Usage: python3 build/patch_ru_pds_ded.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = "R=mrate(inc),ded=Math.min(c,400000)*R,"
NEW = "ded=ndfl(inc)-ndfl(Math.max(0,inc-Math.min(c,400000))),"
p = os.path.join(root, 'ru', 'programma-dolgosrochnyh-sberezhenij.html')
n = 0
if os.path.exists(p):
    s = open(p, encoding='utf-8').read()
    if OLD in s and 'function ndfl(' in s:
        open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n = 1
print('ru pds deduction fixed', n)
