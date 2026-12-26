"""Deutsche Rechnerseiten (<html lang="de…">) mit dem gemeinsamen num()-Eingabeparser: '1.75' (Punkt als Dezimalzeichen,
wie am Handy oder bei englischer Tastatur) wurde als 175 gelesen, weil alle Punkte als Tausenderpunkte entfernt wurden
(Spritpreis 1.75 €/l → 306 € statt 51 € für 450 km). Jetzt: kein Komma und genau ein Punkt mit 1–2 oder 4+ Nachkommastellen
→ Dezimalpunkt. '35.000' (drei Stellen) bleibt wie bisher 35000, '1,75' und '1.234,5' unverändert. — läuft beim Deploy (2026-12-15).
Usage: python3 build/patch_de_num_dot.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = "s=s.replace(/\\./g,'').replace(',','.');const v=parseFloat(s)"
NEW = "s=(s.indexOf(',')<0&&/^-?\\d*\\.(\\d{1,2}|\\d{4,})$/.test(s))?s:s.replace(/\\./g,'').replace(',','.');const v=parseFloat(s)"
n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding='utf-8').read()
        if OLD in s and '<html lang="de' in s[:3000]:
            open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('de num() decimal point fixed', n)
