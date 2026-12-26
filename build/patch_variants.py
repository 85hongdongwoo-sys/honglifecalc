"""대량 변형 페이지 정리 — 배포 때 실행 (2026-12-15, 애드센스 '콘텐츠 품질 낮음' 대비).

검색 제외(noindex) 상태인 변형 페이지를 그 언어의 입력형 대표 도구로 옮긴다(이동 안내 페이지로 교체).
- /<언어>/mbti/*   → 그 언어 MBTI 궁합 도구(궁합 페이지) 또는 성격 검사(유형 설명 페이지)
- /<언어>/zodiac/* → 그 언어 띠·별자리 도구 (없으면 영어 도구)
- /<언어>/saju/*   → 그 언어 사주 도구
- /<언어>/iq/*     → 그 언어 IQ 테스트
- /<나라>/salary/<금액>.html, /<나라>/hourly/<금액>.html → 그 나라 월급·시급 입력 도구(/<나라>/salary/, /hourly/)
- /<나라>/<폴더>/ 안에서 숫자(금액·나이·연도)만 다르고 나머지 주소가 같은 쪽이 5개 이상이면 그 폴더 대표 쪽(같은 금액이 표로 있음)으로
  (2026-12-26 사용자: "비슷하면 합치고, 조금 다른 것은 다른 키워드"). 한국어는 네이버에 열려 있어 제외. 주제가 다른 쪽은 그대로.
검색에 열려 있는 변형 페이지(서치 콘솔·유사도 검사를 통과한 것)는 그대로 둔다.
이동 안내 페이지: 즉시 이동(meta refresh + location.replace) + canonical + noindex, 광고·통계 코드 없음.
반드시 patch_simgate.py(검색 제외 결정) 뒤에 실행. 멱등.
Usage: python3 build/patch_variants.py _site"""
import os, re, sys, json

root = sys.argv[1] if len(sys.argv) > 1 else '_site'
FAM = ('mbti', 'zodiac', 'saju', 'iq')
AMT = ('salary', 'hourly')
NOIDX = re.compile(r'<meta name="(?:robots|googlebot)" content="[^"]*noindex', re.I)
MARK = '<!--hl:moved-->'

RX = {
    'mbti_c': re.compile(r'compat|kompat|keserasian|kecocokan|uyum|hop-nhau|kompatybil'),
    'mbti_t': re.compile(r'^(?=.*(?:mbti|16-person|16-tipi|personaliti|kepribadian|trac-nghiem))(?=.*(?:test|tes-|ujian|trac-nghiem|16-))'),
    'mbti': re.compile(r'mbti|16-person|16-tipi'),
    'zodiac': re.compile(r'zodiac|zodiak|kinesisk|con-giap'),
    'zodiac2': re.compile(r'shio|burc|horoscop'),
    'saju': re.compile(r'saju'),
    'iq': re.compile(r'(^|-)iq(-|\.)'),
}
EN = {'mbti_c': '/en/mbti-compatibility.html', 'mbti_t': '/en/mbti-compatibility.html', 'zodiac': '/en/chinese-zodiac-calculator.html',
      'saju': '/en/korean-saju-calculator.html', 'iq': '/en/iq-test.html'}
KO = {'mbti_c': '/ko/mbti.html', 'mbti_t': '/ko/mbti.html', 'zodiac': '/ko/chinese-zodiac-calculator.html', 'saju': '/ko/saju.html', 'iq': '/ko/iq-test.html'}


def read(p):
    try:
        return open(p, encoding='utf-8').read()
    except Exception:
        return ''


def indexable(rel):
    s = read(os.path.join(root, rel.lstrip('/')))
    return bool(s) and not NOIDX.search(s) and MARK not in s


_cache = {}


def target(lang, kind):
    key = (lang, kind)
    if key in _cache:
        return _cache[key]
    t = None
    if lang == 'ko' and kind in KO and os.path.exists(os.path.join(root, KO[kind].lstrip('/'))):
        t = KO[kind]
    else:
        d = os.path.join(root, lang)
        files = sorted(f for f in os.listdir(d) if f.endswith('.html')) if os.path.isdir(d) else []
        order = {'mbti_c': ['mbti_c', 'mbti'], 'mbti_t': ['mbti_t', 'mbti_c', 'mbti'], 'zodiac': ['zodiac', 'zodiac2']}.get(kind, [kind])
        for k in order:
            c = [f for f in files if RX[k].search(f) and 'kpop' not in f]
            if k == 'mbti_c':
                c = [f for f in c if 'mbti' in f]
            c = [f'/{lang}/{f}' for f in c]
            c.sort(key=lambda x: (not indexable(x), len(x)))
            if c:
                t = c[0]
                break
        if not t or (kind == 'zodiac' and RX['zodiac2'].search(t) and lang == 'en'):
            t = EN.get(kind)
    _cache[key] = t
    return t


def stub(lang, url):
    return ('<!doctype html><html lang="%s"><head><meta charset="utf-8">%s<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="robots" content="noindex,follow"><link rel="canonical" href="https://honglifecalc.com%s">'
            '<meta http-equiv="refresh" content="0;url=%s"><title>Moved</title>'
            '<script>location.replace("%s"+location.search+location.hash)</script></head>'
            '<body><p><a href="%s">%s</a></p></body></html>') % (lang, MARK, url, url, url, url, url)


moved = {}
for lang in sorted(os.listdir(root)):
    d = os.path.join(root, lang)
    if not os.path.isdir(d):
        continue
    for fam in FAM + AMT:
        fd = os.path.join(d, fam)
        if not os.path.isdir(fd):
            continue
        for dp, _, fn in os.walk(fd):
            for f in fn:
                if not f.endswith('.html'):
                    continue
                p = os.path.join(dp, f)
                s = read(p)
                if MARK in s or not NOIDX.search(s):
                    continue
                if fam in AMT:
                    if dp != fd or f == 'index.html':
                        continue  # 금액 페이지만 (입력 도구인 목록 페이지는 유지)
                    t = f'/{lang}/{fam}/'
                elif fam == 'mbti':
                    t = target(lang, 'mbti_c' if RX['mbti_c'].search(f) else 'mbti_t')
                else:
                    t = target(lang, fam)
                if not t or not os.path.exists(os.path.join(root, t.lstrip('/') + ('index.html' if t.endswith('/') else ''))):
                    continue
                lg = (re.search(r'<html[^>]*lang="([^"]+)"', s) or [None, lang])[1]
                open(p, 'w', encoding='utf-8').write(stub(lg, t))
                moved['/' + os.path.relpath(p, root).replace(os.sep, '/')] = t

# 숫자만 다른 쪽 → 폴더 대표 쪽 (묶는 규칙·제외 목록은 build/sim/amount_groups.py)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sim'))
from amount_groups import groups
for hub, fs in groups(root).items():
    for f in fs:
        p = os.path.join(root, hub.strip('/'), f)
        s = read(p)
        if MARK in s or not NOIDX.search(s):
            continue
        lg = (re.search(r'<html[^>]*lang="([^"]+)"', s) or [None, hub.split('/')[1]])[1]
        open(p, 'w', encoding='utf-8').write(stub(lg, hub))
        moved[hub + f] = hub

by = {}
for k, v in moved.items():
    by.setdefault(k.split('/')[2], 0)
    by[k.split('/')[2]] += 1
print('variants moved:', len(moved), by)
