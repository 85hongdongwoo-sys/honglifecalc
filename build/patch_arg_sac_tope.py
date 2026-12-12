"""Argentina aguinaldo calculator: employee aportes (17 %) on the SAC must be capped at 50 % of the monthly base imponible
máxima (proportional to days worked for a SAC proporcional) — run at deploy time (2026-12-12).
Original: ap=sac*.17 with no cap, so a best salary of $8.000.000 showed $680.000 of aportes instead of $422.210,64.
Sources (checked 2026-12-12): Resolución ANSES 327/2026, Boletín Oficial 01/12/2026 (base imponible máxima $4.967.183,95 from
devengado diciembre 2026); ARCA Libro de Sueldos Digital Guía 28 (SAC tope = 50 % of the monthly tope, SAC proporcional by
days) and Guía 31 (topes apply to aportes SIPA, INSSJP, obra social).
/arg/sueldo-neto.html already has the cap through overlay (build/pages/arg_sueldo_neto.py).
Usage: python3 build/patch_arg_sac_tope.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = 'const sac=b/2*dt/tot,ap=sac*.17;'
NEW = 'const TOPE=4967183.95,sac=b/2*dt/tot,ap=Math.min(sac,TOPE/2*dt/tot)*.17;'
OLD_NOTE = 'El neto no incluye retención de Ganancias.</p>'
NEW_NOTE = ('El neto no incluye retención de Ganancias. Aportes con tope: 50 % de la base imponible máxima de diciembre 2026 '
            '($4.967.183,95, Res. ANSES 327/2026), proporcional a los días.</p>')
n = 0
for dp, dn, fn in os.walk(os.path.join(root, 'arg')):
    for f in fn:
        if f.endswith('.html'):
            p = os.path.join(dp, f)
            s = open(p, encoding='utf-8').read()
            if OLD in s:
                s = s.replace(OLD, NEW).replace(OLD_NOTE, NEW_NOTE, 1)
                open(p, 'w', encoding='utf-8').write(s); n += 1
print('arg SAC tope fixed', n)
