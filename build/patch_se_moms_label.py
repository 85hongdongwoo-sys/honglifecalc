"""Svenska momskalkylatorn: tredje resultatraden (priset inkl. moms) hade fel etikett
"Bidrag + lån per studievecka" (kopierad från CSN-sidan). Beloppet var rätt, bara texten fel.
Samma kalkylkod som /dk/momsberegner.html, /dk/vat-calculator.html, /no/*, /se/vat-calculator.html;
bara denna sida hade felet (grep 2026-12-17). Körs vid deploy.
Usage: python3 build/patch_se_moms_label.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = "['Bidrag + lån per studievecka',mf(gross,2)]"
NEW = "['Pris inkl. moms',mf(gross,2)]"
n = 0
p = os.path.join(root, 'se', 'momskalkylator.html')
if os.path.exists(p):
    s = open(p, encoding='utf-8').read()
    if OLD in s:
        open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('se moms label fixed', n)
