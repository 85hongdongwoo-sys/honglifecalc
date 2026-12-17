"""Australia: /au/au.js pay-calculator note said the Medicare levy surcharge starts "above ~$101k" (the 2025-26 single
threshold). For 2026-27 the single base tier is $105,000 (family $210,000) — deploy-time text fix (2026-12-17).
Source: ATO, Medicare levy surcharge income, thresholds and rates (updated 22 June 2026), checked 2026-12-17
https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates
Usage: python3 build/patch_au_mls.py _site   (idempotent)"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = 'Medicare levy surcharge (no private hospital cover above ~$101k) is not included.'
NEW = 'Medicare levy surcharge (no private hospital cover, single income over $105,000 in 2026-27) is not included.'
n = 0
p = os.path.join(root, 'au', 'au.js')
if os.path.exists(p):
    s = open(p, encoding='utf-8').read()
    if OLD in s and NEW not in s:
        open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('au MLS note fixed', n)
