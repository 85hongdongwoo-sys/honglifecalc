"""Line-list calculators (one amount per line): a line typed with a currency sign or 원 — "35,000원", "₩35,000", "$45" —
was read as NaN and the page showed "이 줄을 확인하세요 / check this line". Strip common currency signs as well as commas.
Pages: /en|ko/money/date-expense-settle-calculator.html, /en|ko/money/bucket-list-cost-calculator.html,
/en|ko/home/grocery-calculator.html, /en|ko/home/generator-wattage-calculator.html (the /ko date page is already fixed in overlay).
Idempotent, run at deploy after overlay (2026-12-13). Usage: python3 build/patch_line_parse_cur.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = '.trim().replace(/,/g,"")'
NEW = '.trim().replace(/[,₩$€£¥₹원]/g,"")'
n = 0
for lang in ('en', 'ko'):
    for rel in ('money/date-expense-settle-calculator.html', 'money/bucket-list-cost-calculator.html',
                'home/grocery-calculator.html', 'home/generator-wattage-calculator.html'):
        p = os.path.join(root, lang, rel)
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        if OLD in s:
            open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('line parse currency fixed', n)
