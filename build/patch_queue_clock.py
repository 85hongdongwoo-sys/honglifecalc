"""Ticketing queue wait calculator: the 'your turn' clock was passed through %1440, so a time after midnight lost the
'(+1 day)' marker that clock() already supports (23:52 + 41 min 50 s showed only 00:34). Run at deploy (2026-12-12).
/ko/home/ticketing-queue-wait-calculator.html is fixed through overlay (build/pages/ko_ticketing_queue.py); this patch
fixes the same code on the other language pages (/en/home/ticketing-queue-wait-calculator.html).
Usage: python3 build/patch_queue_clock.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = 'F["clock"]((pclock(nw)+wt/60)%1440)'
NEW = 'F["clock"](pclock(nw)+wt/60)'
n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.startswith('ticketing-queue') and f.endswith('.html'):
            p = os.path.join(dp, f)
            s = open(p, encoding='utf-8').read()
            if OLD in s:
                open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('queue clock fixed', n)
