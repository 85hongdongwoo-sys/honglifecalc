"""Emergency-fund calculators (2026-12-12; same bug patch_retire_never.py fixed on retirement pages) showed the DEBT message
("never paid off at this payment") when the savings target can't be reached. Replace it with a
savings message in the page language. Only the emergency-fund calc signature below is touched; real debt pages keep theirs.
Usage: python3 build/patch_save_never.py _site   (idempotent)"""
import os, re, sys

MSG = {
    'en': "Not reached at this monthly saving",
    'es': "Con este ahorro mensual no se alcanza la meta",
    'pt': "Com este valor mensal a meta não é alcançada",
    'it': "Con questo risparmio mensile l’obiettivo non si raggiunge",
    'fr': "Objectif jamais atteint avec cette épargne mensuelle",
    'de': "Mit dieser Sparrate wird das Ziel nie erreicht",
    'nl': "Met dit maandbedrag haal je het doel nooit",
    'sv': "Målet nås aldrig med detta månadssparande",
    'da': "Målet nås aldrig med denne månedlige opsparing",
    'nb': "Målet nås aldri med dette månedlige sparebeløpet",
    'no': "Målet nås aldri med dette månedlige sparebeløpet",
    'tr': "Bu aylık birikimle hedefe ulaşılamaz",
    'pl': "Przy tej kwocie miesięcznej cel nie zostanie osiągnięty",
    'id': "Dengan tabungan bulanan ini target tidak akan tercapai",
    'ms': "Sasaran tidak akan dicapai dengan simpanan bulanan ini",
    'vi': "Với số tiền tiết kiệm hằng tháng này sẽ không đạt mục tiêu",
    'ar': "لن يتحقق الهدف بهذا الادخار الشهري",
    'hi': "इस मासिक बचत से लक्ष्य कभी पूरा नहीं होगा",
    'ja': "この積立額では目標に届きません",
    'zh-hans': "按此每月存款金额无法达到目标",
    'zh-cn': "按此每月存款金额无法达到目标",
    'zh-hant': "照此每月存款金額無法達到目標",
    'zh-tw': "照此每月存款金額無法達到目標",
}
SIGS = ["m<0?O.never:nn(m,0)"]  # retirement pages: already fixed by patch_retire_never.py


def msg(lang):
    l = lang.lower()
    for k in (l, '-'.join(l.split('-')[:2]), l.split('-')[0]):
        if k in MSG:
            return MSG[k]
    return None


def main(root):
    n = 0; skip = []
    for d, _, fs in os.walk(root):
        for f in fs:
            if not f.endswith('.html'):
                continue
            p = os.path.join(d, f)
            s = open(p, encoding='utf-8').read()
            if not any(x in s for x in SIGS):
                continue
            m = re.search(r'<html lang="([^"]+)"', s)
            t = msg(m.group(1)) if m else None
            if not t:
                skip.append(p); continue
            lit = '"' + t.replace('"', '\\"') + '"'
            for x in SIGS:
                s = s.replace(x, x.replace('O.never', lit))
            open(p, 'w', encoding='utf-8').write(s); n += 1
    print('patch_save_never:', n, 'files; skipped (no lang msg):', skip[:10])


if __name__ == '__main__':
    main(sys.argv[1])
