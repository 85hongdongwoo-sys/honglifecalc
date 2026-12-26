"""US senior deduction article: fix the joint phase-out end point — run at deploy (2026-12-16).
/us/tax-refund/senior-deduction-2026.html said a couple's $12,000 "shrinks to zero at $350,000". Under 26 U.S.C.
151(d)(5)(C)(iii) "the $6,000 amount" (per qualified individual) is reduced by 6% of MAGI over $150,000 (joint), and the
2026 Schedule 1-A works it on line 41 and enters it once per spouse (lines 42a/42b), so both reach zero at $250,000.
Sources: https://uscode.house.gov/us/usc/t26/s151/ , https://www.irs.gov/pub/irs-pdf/f1040s1a.pdf (checked 2026-12-16).
Idempotent. Usage: python3 build/patch_us_senior_couple.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = 'Married with two qualifying spouses: $12,000 shrinks to zero at $350,000.'
NEW = ('Married filing jointly: the 6% cut applies to each spouse’s $6,000, so $12,000 becomes $6,000 at $200,000 '
       'and zero at $250,000.')
n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.endswith('.html'):
            p = os.path.join(dp, f)
            try:
                s = open(p, encoding='utf-8').read()
            except Exception:
                continue
            if OLD in s:
                open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('us senior couple phase-out text fixed', n)
