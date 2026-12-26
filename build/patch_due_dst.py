"""Pregnancy due-date pages (es/id/it/nl/pl; tw is fixed in its overlay): dates were added as milliseconds
(l.getTime()+n*864e5) and the week count used Math.floor. In a browser on a DST time zone the due date after the autumn
clock change came out one day early (LMP 2026-06-01 → 7 Mar 2027 instead of 8 Mar in Europe/Amsterdam) and the week count
could lose a day. Uses calendar-day arithmetic; the default LMP (today − 70 days) now uses the local date, not UTC (2026-12-08).
Idempotent — run at deploy after overlay. Usage: python3 build/patch_due_dst.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
R = [("const due=new Date(l.getTime()+(280+adj)*864e5),con=new Date(l.getTime()+(14+adj)*864e5),now=new Date();now.setHours(0,0,0,0);\n const ga=Math.floor((now-l)/864e5)-adj",
      "const D=n=>new Date(l.getFullYear(),l.getMonth(),l.getDate()+Math.round(n)),due=D(280+adj),con=D(14+adj),now=new Date();now.setHours(0,0,0,0);\n const ga=Math.round((now-l)/864e5)-Math.round(adj)"),
     ("if(!$('d').value){const t=new Date(Date.now()-70*864e5);$('d').value=t.toISOString().slice(0,10)}",
      "if(!$('d').value){const t=new Date();t.setDate(t.getDate()-70);$('d').value=t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0')}")]
n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if f != 'pregnancy-due-date-calculator.html':
            continue
        p = os.path.join(d, f)
        s = open(p, encoding='utf-8').read()
        if R[0][0] not in s:
            continue
        for a, b in R:
            s = s.replace(a, b)
        open(p, 'w', encoding='utf-8').write(s); n += 1
print('due-date DST fixed', n)
