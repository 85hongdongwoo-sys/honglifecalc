"""UK pages: fix the higher-rate band in the shared itax() helper — run at deploy (2026-12-03).
The original helper capped the 40% band at 125140-37700-(12570-p) of taxable income. Once the personal
allowance (p) is tapered away, that cap falls to £74,870, so 45% was charged from £112,570 of taxable income
(total income above about £118,855) instead of from £125,140. Example: £200,000 income was over-taxed by £628.50.
Correct rule (2026/27): basic rate on the first £37,700 of taxable income, higher rate up to £125,140, additional rate above.
Source: GOV.UK Income Tax rates (https://www.gov.uk/income-tax-rates) and HMRC Rates and thresholds for employers
2026 to 2027 (https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2026-to-2027), checked 2026-12-03.
Idempotent. Usage: python3 build/patch_uk_itax.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = 'h=Math.min(Math.max(0,t-37700),125140-37700-(12570-p))'
NEW = 'h=Math.min(Math.max(0,t-37700),125140-37700)'
n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.endswith('.html') or f.endswith('.js'):
            p = os.path.join(dp, f)
            try:
                s = open(p, encoding='utf-8').read()
            except Exception:
                continue
            if OLD in s:
                open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('uk itax higher-band fixed', n)
