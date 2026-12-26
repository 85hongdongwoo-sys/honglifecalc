"""허브(메인·나라 첫 화면)의 '많이 쓰는 계산기' 목록을 서치 콘솔에서 실제로 노출·클릭이 많은 페이지로 채운다.
build/popular.json (허브별 순서) → 앞에서부터 최대 5개, 모자라면 원래 목록으로 채움. 검색 제외(noindex) 페이지는 건너뜀.
배포 때 patch_simgate 다음에 실행."""
import html, json, os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
cfg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'popular.json'), encoding='utf-8'))['hubs']
N = 5
def fpath(u):
    return os.path.join(root, u.lstrip('/') + ('index.html' if u.endswith('/') else ''))
def info(u):
    f = fpath(u)
    if not os.path.isfile(f):
        return None
    s = open(f, encoding='utf-8', errors='ignore').read(20000)
    if re.search(r'<meta name="robots"[^>]*noindex', s) or 'hl-sim-hold' in s or 'http-equiv="refresh"' in s.lower():
        return None
    h = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    t = re.sub(r'<[^>]+>', '', h.group(1)).strip() if h else ''
    if not t:
        m = re.search(r'<title>(.*?)</title>', s, re.S)
        t = re.split(r'\s+[|–—]\s+', html.unescape(m.group(1)).strip())[0] if m else u
    t = html.unescape(t)
    return t[:46].rstrip() + ('…' if len(t) > 46 else '')
done = 0
for hub, lst in cfg.items():
    hf = fpath(hub if hub == '/' else '/' + hub + '/')
    if not os.path.isfile(hf):
        continue
    s = open(hf, encoding='utf-8').read()
    m = re.search(r'<ol class="hlh-pop">(.*?)</ol>', s, re.S)
    if not m:
        continue
    old = re.findall(r'<li><a href="([^"]+)"><em>\d+</em><span><b>(.*?)</b>(<small>.*?</small>)?</span></a></li>', m.group(1), re.S)
    small = {u: sm for u, _, sm in old}
    items, seen = [], set()
    for u in lst:
        if len(items) >= N or u in seen:
            continue
        t = info(u)
        if t:
            items.append((u, html.escape(t), small.get(u, ''))); seen.add(u)
    for u, b, sm in old:
        if len(items) >= N:
            break
        if u not in seen:
            items.append((u, b, sm)); seen.add(u)
    new = '<ol class="hlh-pop">' + ''.join(f'<li><a href="{u}"><em>{i}</em><span><b>{b}</b>{sm}</span></a></li>' for i, (u, b, sm) in enumerate(items, 1)) + '</ol>'
    s = s[:m.start()] + new + s[m.end():]
    open(hf, 'w', encoding='utf-8').write(s); done += 1
print('popular lists:', done)
