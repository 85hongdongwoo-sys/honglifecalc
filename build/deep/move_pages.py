"""합친 쪽 옮기기 (2026-12-27): 새 디자인·유사도 검사 뒤, 사이트맵 마지막 정리 앞에서 실행.
build/deep/moved.json {옛 주소: 새 주소#나라}. 모든 쪽의 링크를 새 주소로 바꾸고, 옛 쪽은 바로 이동하는 쪽으로 바꾼다.
새 쪽이 없으면 그 줄은 건너뛴다(옛 쪽 그대로). 사용: python3 build/deep/move_pages.py _site"""
import json, os, re, sys
from multiprocessing import get_context
S = sys.argv[1] if len(sys.argv) > 1 else '_site'; B = 'https://honglifecalc.com'
M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'moved.json')))
ok = lambda u: os.path.isfile(os.path.join(S, u.split('#')[0].lstrip('/'))) and 'id="x-root"' in open(os.path.join(S, u.split('#')[0].lstrip('/')), encoding='utf-8').read()
M = {a: b for a, b in M.items() if ok(b) and os.path.isfile(os.path.join(S, a.lstrip('/')))}
RX = re.compile(r'(href=["\'])(?:%s)?(%s)(?:[?#][^"\']*)?(["\'])' % (re.escape(B), '|'.join(map(re.escape, M)))) if M else None
RJ = re.compile(r'"(%s)"' % '|'.join(map(re.escape, M))) if M else None
def one(f):
    s = open(f, encoding='utf-8', errors='ignore').read()
    if f.endswith('.json'): t = RJ.sub(lambda m: '"' + M[m[1]] + '"', s)
    else:
        s0 = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="%s(?:%s)">\s*' % (re.escape(B), '|'.join(map(re.escape, M))), '', s)
        t = RX.sub(lambda m: m[1] + M[m[2]] + m[3], s0)
        cc = os.path.relpath(f, S).split(os.sep)  # 같은 폴더 안 상대 주소
        if len(cc) == 2: t = re.sub(r'(href=["\'])([\w-]+\.html)(?:[?#][^"\']*)?(["\'])', lambda m: m[1] + M.get('/%s/%s' % (cc[0], m[2]), m[0][len(m[1]):-1]) + m[3], t)
        t = re.sub(r'"(?:url|item|@id)":\s*"%s(%s)"' % (re.escape(B), '|'.join(map(re.escape, M))), lambda m: m[0].replace(m[1], M[m[1]].split('#')[0]), t)
    if t != s: open(f, 'w', encoding='utf-8').write(t); return 1
    return 0
if __name__ == '__main__' and M:
    old = {os.path.join(S, a.lstrip('/')) for a in M}; F = []
    for d, _, fs in os.walk(S):
        F += [os.path.join(d, f) for f in fs if (f.endswith('.html') or (f.endswith('.json') and os.path.basename(d) == 'search')) and os.path.join(d, f) not in old]
    with get_context('fork').Pool() as P: n = sum(P.imap_unordered(one, F, 200))
    for a, b in M.items():
        u = b.split('#')[0]
        open(os.path.join(S, a.lstrip('/')), 'w', encoding='utf-8').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><!--hl:moved--><title>Moved</title><link rel="canonical" href="%s%s"><meta http-equiv="refresh" content="0;url=%s"><script>location.replace(%s)</script></head><body><p><a href="%s">honglifecalc.com%s</a></p></body></html>' % (B, u, b, json.dumps(b), b, u))
    print('옮긴 쪽', len(M), '링크 고친 쪽', n)
