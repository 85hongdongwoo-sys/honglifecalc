"""결과 이미지(인스타 4:5 카드) 다듬기 — /ko/assets/share.js 배포본을 고친다.
사이트 이름·주소는 작게, 결과 숫자가 주인공. 색은 사이트 공통(남색·보라)."""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
R = [
    ('var l="#B8862B",h="#12305C"', 'var l="#6366F1",h="#0F172A"'),
    ('r.fillStyle="#0B1F3F",r.fillRect(0,0,e,1350)', 'r.fillStyle="#1E1B4B",r.fillRect(0,0,e,1350)'),
    ('r.fillStyle=l,r.font="800 44px "+x,r.fillText(s.site,c(80),128),r.fillStyle="rgba(255,255,255,.72)",r.font="600 30px "+x,r.fillText("ko"===i?"Hong Life":"honglifecalc.com",c(80),172)',
     'r.fillStyle="rgba(255,255,255,.78)",r.font="700 26px "+x,r.fillText(s.site,c(80),96)'),
    ('U(r,72,220,936,900,40)', 'U(r,72,140,936,1020,40)'),
    ('U(r,o?824:136,276,120,8,4)', 'U(r,o?824:136,196,120,8,4)'),
    ('var w=330+Math.max(0,(730-m)/2)', 'var w=250+Math.max(0,(850-m)/2)'),
    ('m<=750)break', 'm<=850)break'),
    ('u=M(),g=1,m=0,b=0;b<6;b++)', 'u=M(),g=1.45,m=0,b=0;b<10;b++)'),
    ('r.strokeStyle="rgba(184,134,43,.45)"', 'r.strokeStyle="rgba(99,102,241,.3)"'),
    ('r.fillStyle="#ffffff",r.font="700 38px "+x,r.fillText("honglifecalc.com"', 'r.fillStyle="rgba(255,255,255,.62)",r.font="600 24px "+x,r.fillText("honglifecalc.com"'),
    ('o?1e3:80,1230)', 'o?1e3:80,1236)'),
    ('r.fillStyle=l,r.font="600 30px "+x;try{S=', 'r.fillStyle="rgba(255,255,255,.62)",r.font="500 24px "+x;try{S='),
    ('r.fillText(S,o?80:1e3,1230),r.fillStyle=l,r.fillRect(80,1264,920,3)', 'r.fillText(S,o?80:1e3,1236),r.fillStyle="rgba(255,255,255,.18)",r.fillRect(80,1266,920,2)'),
]
n = 0
for d, _, fs in os.walk(os.path.join(root, 'ko', 'assets')):
    for f in fs:
        if f != 'share.js': continue
        p = os.path.join(d, f); s = open(p, encoding='utf-8').read(); miss = []
        for a, b in R:
            if a in s: s = s.replace(a, b, 1)
            else: miss.append(a[:40])
        open(p, 'w', encoding='utf-8').write(s); n += 1
        print('sharecard:', p, 'missing:', miss)
print('sharecard files', n)
