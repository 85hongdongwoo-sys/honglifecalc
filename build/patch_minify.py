"""사이트 크기 줄이기 (2026-12-25) — GitHub Pages 1 GB 한도. 배포 단계 맨 끝 쪽(사이트맵 정리 뒤, 시험지 PDF 한도 정리 앞)에서 실행.
보이는 글자·제목·메타·canonical·hreflang·구조화 데이터(JSON-LD)는 건드리지 않고 바이트만 줄인다.
  1) 여러 페이지에 글자 하나까지 똑같이 들어 있는 큰 <style>·<script> 덩어리를 공용 파일(/assets/sh/<내용 해시>.css|.js)로 빼고
     그 자리에 연결 줄(<link rel=stylesheet>·<script src>)을 둔다 — 같은 자리라 적용·실행 순서가 같고, 이름이 내용 해시라 예전 캐시와 섞이지 않는다
  2) 계산기 엔진 스크립트에 수천 쪽 똑같이 들어 있는 순수 수학 함수 줄(감마·베타·정규분포·행렬 등, 아래 MATH 목록)을 공용 파일 하나로 빼고
     페이지에는 이름만 받아 오는 한 줄을 둔다 (공용 파일은 바로 앞 동기 <script src> 로 읽음). 목록 줄이 모두 글자 그대로 있는 쪽만 바꿈
  3) HTML 주석 지우기 (조건부 주석·옮긴 쪽 표시 <!--hl:moved-->·글자와 글자 사이에 딱 붙은 주석은 남김)
  4) 태그 밖 공백 묶음에서 띄어쓰기·탭만 빼고 줄바꿈은 남김(한 글자 이상 늘 남김)
     — pre·textarea·code·script·style·title 안, 그리고 white-space:pre 계열을 쓰는 쪽은 통째로 건드리지 않음
  5) 인라인 <style> 의 CSS 주석·겹친 공백 빼기 (따옴표 안은 그대로)
  6) 어디에서도 쓰지 않는 공유 카드 그림(assets/og/*.png) 지우기
  7) 설명 그림(인라인 SVG): 모든 <text> 에 똑같이 붙은 긴 font-family 를 그림 안 <g> 하나로 올려 물려받게 하고(값이 다른 글자는 그대로),
     내용 없는 SVG 요소를 <x/> 로 닫고, 좌표 숫자 끝의 '.0' 을 뺀다 (숫자 값은 같음). foreignObject·use·script·style 이 있는 그림은 건드리지 않음
사용: python3 build/patch_minify.py _site [--dry]"""
import hashlib, os, re, sys
from collections import Counter

ROOT = sys.argv[1] if len(sys.argv) > 1 else '_site'
DRY = '--dry' in sys.argv
OUT = os.environ.get('HLM_OUT')          # 시험용: 바뀐 파일을 이 폴더에 따로 씀(원본 그대로)
ONLY = set(open(os.environ['HLM_ONLY']).read().split()) if os.environ.get('HLM_ONLY') else None


def wpath(rel):
    p = os.path.join(OUT or ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return p
SH = 'assets/sh'
MIN_BLOCK = int(os.environ.get("HLM_MIN_BLOCK", 200))      # 이보다 작은 덩어리는 빼도 이득이 적음
MIN_COUNT = int(os.environ.get("HLM_MIN_COUNT", 10))       # 같은 덩어리가 이만큼 이상 있어야 공용 파일로 뺌

BLOCK = re.compile(r'<(style|script)\b([^>]*)>(.*?)</\1\s*>', re.S | re.I)
PRE_CSS = re.compile(r'white-space\s*:\s*(?:pre|break-spaces)|whiteSpace|/qa\.css|/st\.css', re.I)
ATTR_OK_STYLE = re.compile(r'^(?:\s+id="[\w-]+")?(?:\s+media="[^"<>]*")?\s*$')
ATTR_OK_SCRIPT = re.compile(r'^(?:\s+id="[\w-]+")?\s*$')
ENG = "(function(){'use strict';"

# 2) 엔진에서 뺄 순수 수학 줄: 첫 이름 → 그 줄이 정의하는 이름들. A 묶음은 모두 있어야, B 묶음은 있으면 뺌
MATH_A = [('gcd', 'gcd lcm'), ('isP', 'isP'), ('fac', 'fac'), ('facS', 'facS'), ('sum', 'sum mean srt'), ('quant', 'quant median'),
          ('vr', 'vr'), ('lgam', 'lgam'), ('gam', 'gam'), ('fact', 'fact'), ('lfact', 'lfact comb perm'), ('erfc', 'erfc'), ('erf', 'erf'),
          ('ncdf', 'ncdf npdf'), ('ninv', 'ninv'), ('betacf', 'betacf'), ('ibeta', 'ibeta'), ('igam', 'igam'), ('tcdf', 'tcdf chicdf fcdf'),
          ('inv', 'inv'), ('det', 'det'), ('rref', 'rref'), ('minv', 'minv'), ('mmul', 'mmul tr'), ('sq', 'sq')]
MATH_B = [('ptime', 'ptime'), ('pclock', 'pclock')]
# 페이지마다 다른 것(나라별 숫자 표기 g·m·n·p, 번역 TX, 날짜 LC, $·pad 등)을 쓰는 줄은 넣지 않음


def html_files():
    for dp, dn, fn in os.walk(ROOT):
        for f in fn:
            if f.endswith('.html'):
                yield os.path.join(dp, f)


def h12(s):
    return hashlib.sha1(s.encode('utf-8', 'surrogateescape')).hexdigest()[:12]


def inside_foreign(t, pos):
    """svg·template·noscript 안이면 True (그 안에서는 link/script src 로 바꾸지 않음)"""
    pre = t[max(0, pos - 30000):pos].lower()
    for tag in ('svg', 'template', 'noscript'):
        if len(re.findall(r'<' + tag + r'\b', pre)) > pre.count('</' + tag):
            return True
    return False


def css_portable(body):
    for m in re.finditer(r'url\(\s*([\'"]?)([^)\'"]*)\1\s*\)', body):
        u = m.group(2).strip()
        if not u.startswith(('/', 'data:', 'http:', 'https:', '#')):
            return False   # 상대 주소는 다른 폴더로 옮기면 깨짐
    return '@import' not in body


def js_portable(body):
    return 'currentScript' not in body and 'document.write' not in body


def css_min(s):
    """CSS 주석 빼기·공백 묶음 1칸·{ } ; 앞뒤 공백 빼기 — 따옴표 안은 그대로"""
    out = []; i = 0; n = len(s)
    while i < n:
        c = s[i]
        if c in '"\'':
            j = i + 1
            while j < n and s[j] != c:
                if s[j] == '\n':
                    return s          # 이상한 문자열: 손대지 않음
                j += 2 if s[j] == '\\' else 1
            out.append('\0' + s[i:j + 1] + '\0'); i = j + 1; continue
        if s.startswith('/*', i):
            j = s.find('*/', i + 2)
            if j < 0:
                return s
            i = j + 2; out.append(' '); continue
        if c in ' \t\r\n\f':
            j = i
            while j < n and s[j] in ' \t\r\n\f':
                j += 1
            out.append(' '); i = j; continue
        out.append(c); i += 1
    parts = ''.join(out).split('\0')
    for k in range(0, len(parts), 2):   # 짝수 칸 = 따옴표 밖
        p = re.sub(r' ?([{};]) ?', r'\1', parts[k])
        parts[k] = p.replace(';}', '}')
    r = ''.join(parts).strip()
    return r


SVG = re.compile(r'<svg\b[^>]*>.*?</svg>', re.S)
NUMATTR = re.compile(r'(\s(?:x|y|x1|y1|x2|y2|cx|cy|r|rx|ry|width|height|font-size|stroke-width|opacity|fill-opacity|stroke-opacity|dx|dy)=")(-?\d+)\.0(")')
EMPTY = re.compile(r'<((?!svg\b)[a-zA-Z][\w:-]*)((?:\s+[\w:-]+="[^"<>]*")*)\s*></\1>')
TEXT_OPEN = re.compile(r'<text\b[^>]*>')
HEADPART = re.compile(r'\s*(?:<title\b[^>]*>.*?</title>|<desc\b[^>]*>.*?</desc>|<defs\b[^>]*>.*?</defs>)', re.S)


def svg_min(s, st):
    if s.count('<svg') != 1 or re.search(r'foreignObject|<use\b|<script|<style|<switch', s, re.I):
        return s
    n0 = len(s)
    s = EMPTY.sub(r'<\1\2/>', s)
    s = NUMATTR.sub(r'\1\2\3', s)
    st['svg 빈 요소·.0'] += n0 - len(s)
    texts = TEXT_OPEN.findall(s)
    if len(texts) < 3:
        return s
    ff = Counter()
    for tg in texts:
        m = re.search(r'\sfont-family="([^"]*)"', tg)
        if not m:
            return s                      # 글꼴 없는 글자가 있으면 물려받기가 달라지므로 그만
        ff[m.group(1)] += 1
    fv, c = ff.most_common(1)[0]
    attr = ' font-family="%s"' % fv
    if c < 3 or len(attr) * c < 200:
        return s
    m0 = re.match(r'<svg\b[^>]*>', s)
    pos = m0.end()
    while True:
        m = HEADPART.match(s, pos)
        if not m:
            break
        pos = m.end()
    if '<text' in s[:pos] or not s.endswith('</svg>'):
        return s
    body = s[pos:-6]
    body2 = re.sub(r'<(text|tspan)\b[^>]*>', lambda m: m.group(0).replace(attr, '', 1) if attr in m.group(0) else m.group(0), body)
    r = s[:pos] + '<g' + attr + '>' + body2 + '</g></svg>'
    if len(r) < len(s):
        st['svg 글꼴 물려받기'] += len(s) - len(r)
        return r
    return s


RAW = re.compile(r'<(script|style|textarea|template)\b[^>]*>.*?</\1\s*>|<!--.*?-->', re.S | re.I)


def outside_blocks(t, fn):
    out = []; last = 0
    for m in RAW.finditer(t):
        out.append(fn(t[last:m.start()])); out.append(m.group(0)); last = m.end()
    out.append(fn(t[last:]))
    return ''.join(out)


COMMENT_KEEP = re.compile(r'^\[if|^<!\[endif|^\s*google_ad|^hl:moved$', re.I)   # hl:moved = 옮긴 쪽 표시(뜻이 있는 표시라 남김)
TOK = re.compile(r'<!--.*?-->|<(script|style|pre|textarea|title|code|xmp)\b(?:[^>"\']|"[^"]*"|\'[^\']*\')*>.*?</\1\s*>|<[a-zA-Z/!?](?:[^>"\']|"[^"]*"|\'[^\']*\')*>', re.S | re.I)
WS = re.compile(r'[ \t\r\n\f]{2,}')


def ws_min(seg):
    if len(seg) < 2:
        return seg
    return WS.sub(lambda m: '\n' * m.group(0).count('\n') or ' ', seg)


def text_min(t, ws, st):
    out = []; last = 0
    for mm in TOK.finditer(t):
        seg = t[last:mm.start()]
        out.append(ws_min(seg) if ws else seg)
        tok = mm.group(0)
        if tok.startswith('<!--'):
            body = tok[4:-3]
            pc = t[mm.start() - 1] if mm.start() else '>'
            nc = t[mm.end()] if mm.end() < len(t) else '<'
            if COMMENT_KEEP.search(body) or not (pc.isspace() or pc == '>' or nc.isspace() or nc == '<'):
                out.append(tok)
            else:
                st['comments'] += len(tok)
        else:
            out.append(tok)
        last = mm.end()
    seg = t[last:]
    out.append(ws_min(seg) if ws else seg)
    return ''.join(out)


# ---------------- 자바스크립트 낱말 나누기(도우미 묶음 확인용, 아주 작은 것) ----------------
KW=set('break case catch class const continue debugger default delete do else export extends finally for function if import in instanceof let new return super switch this throw try typeof var void while with yield await async of null true false undefined NaN Infinity'.split())
REGEX_PREV=set('( , = : [ ! & | ? { } ; + - * % < > ~ ^ =>'.split())|{'return','typeof','case','in','of','new','delete','void','throw','else','do'}
ID=re.compile(r'[A-Za-z_$][\w$]*')
def tokens(s):
    """returns list of (kind,val) or None if unsupported (template literal, comment, newline in string)"""
    out=[];i=0;n=len(s);prev=None
    while i<n:
        c=s[i]
        if c in ' \t\r': i+=1; continue
        if c=='\n': i+=1; continue
        if c=='`': return None
        if c in '"\'':
            j=i+1
            while j<n and s[j]!=c:
                if s[j]=='\n': return None
                j+=2 if s[j]=='\\' else 1
            if j>=n: return None
            out.append(('str',s[i:j+1])); prev='str'; i=j+1; continue
        if s.startswith('//',i) or s.startswith('/*',i): return None
        if c=='/':
            if prev is None or prev in REGEX_PREV:
                j=i+1; cls=False
                while j<n:
                    if s[j]=='\\': j+=2; continue
                    if s[j]=='\n': return None
                    if s[j]=='[': cls=True
                    elif s[j]==']': cls=False
                    elif s[j]=='/' and not cls: break
                    j+=1
                if j>=n: return None
                j+=1
                while j<n and (s[j].isalnum()): j+=1
                out.append(('re',s[i:j])); prev='re'; i=j; continue
        m=ID.match(s,i)
        if m:
            v=m.group(0); out.append(('id',v)); prev=v if v in KW else 'id'; i=m.end(); continue
        if c.isdigit() or (c=='.' and i+1<n and s[i+1].isdigit()):
            j=i+1
            while j<n and (s[j].isalnum() or s[j] in '._' or (s[j] in '+-' and s[j-1] in 'eE' and not s[i:i+2].lower()=='0x')): j+=1
            out.append(('num',s[i:j])); prev='num'; i=j; continue
        for p in ('...','===','!==','**=','=>','==','!=','<=','>=','&&','||','??','?.','++','--','+=','-=','*=','/=','%=','**','<<','>>'):
            if s.startswith(p,i):
                out.append(('p',p)); prev=p; i+=len(p); break
        else:
            out.append(('p',c)); prev=c; i+=1
    return out
def used_ids(toks):
    u=set()
    for k,(kind,v) in enumerate(toks):
        if kind!='id' or v in KW: continue
        pv=toks[k-1][1] if k else None
        nx=toks[k+1][1] if k+1<len(toks) else None
        if pv in ('.','?.'): continue
        if nx==':' and pv in ('{',','): continue   # 객체 키
        u.add(v)
    return u
def top_decls(toks):
    """const a=..,b=..;  at depth 0 of this line (line must start with const/let/var)"""
    if not toks or toks[0][1] not in ('const','let','var'): return None
    names=[];d=0;expect=True;skip=False
    for k,(kind,v) in enumerate(toks[1:],1):
        if skip:                      # 한 줄에 'const a=…;const b=…;' 처럼 이어진 선언: 뒤 이름도 모음 (2026-12-25 검토)
            skip=False; expect=True; continue
        if d==0 and kind=='p' and v==';' and k+1<len(toks):
            if toks[k+1]!=('id',toks[0][1]): return None   # ';' 뒤에 다른 문장이 오는 줄은 다루지 않음
            skip=True; expect=False; continue
        if v in '([{' and kind=='p':
            if expect and v=='{' and d==0: return None   # 구조 분해: 다루지 않음
            d+=1; expect=False; continue
        if v in ')]}' and kind=='p': d-=1; continue
        if d==0 and kind=='p' and v==',': expect=True; continue
        if d==0 and kind=='p' and v==';': expect=False; continue
        if expect and kind=='id':
            nx=toks[k+1][1] if k+1<len(toks) else None
            if nx!='=': return None
            names.append(v); expect=False; continue
        expect=False
    return names
def all_decls(s):
    """선언된 이름 전부(깊이 상관 없이, 넉넉히): const/let/var 뒤 이름·구조분해 안 이름, function/class 이름, 화살표·함수 인자"""
    r=set(re.findall(r'\b(?:function|class)\s+([A-Za-z_$][\w$]*)',s))
    for m in re.finditer(r'\b(?:const|let|var)\s+([^;=]*)',s):
        r|=set(ID.findall(m.group(1)))
    for m in re.finditer(r'\b(?:const|let|var)\s+[A-Za-z_$][\w$]*\s*=',s): pass
    r|=set(re.findall(r',\s*([A-Za-z_$][\w$]*)\s*=(?!=|>)',s))
    return r - KW

def _match(toks):
    m = {}; stk = []
    for i, (k, v) in enumerate(toks):
        if k == 'p' and v in '([{':
            stk.append(i)
        elif k == 'p' and v in ')]}':
            if not stk:
                return None
            j = stk.pop(); m[j] = i; m[i] = j
    return m if not stk else None


def _expr_end(toks, m, i):
    """i 부터 시작하는 식의 끝(포함하지 않는 위치): 짝 없는 닫는 괄호나 깊이 0의 , ; 에서 멈춤"""
    n = len(toks)
    while i < n:
        k, v = toks[i]
        if k == 'p' and v in '([{':
            i = m[i] + 1; continue
        if k == 'p' and v in ')]},;':
            return i
        i += 1
    return n


def _stmt_end(toks, m, i):
    if i < len(toks) and toks[i] == ('p', '{'):
        return m[i] + 1
    n = len(toks)
    while i < n:
        k, v = toks[i]
        if k == 'p' and v in '([{':
            i = m[i] + 1; continue
        if k == 'p' and v == ';':
            return i + 1
        if k == 'p' and v in ')]}':
            return i
        i += 1
    return n


def _pattern_ids(toks, m, i):
    """const/let 뒤 이름 또는 구조 분해 패턴 안 이름들, 그리고 패턴 끝 위치"""
    if toks[i][0] == 'id':
        return {toks[i][1]}, i + 1
    if toks[i] in (('p', '{'), ('p', '[')):
        j = m[i]
        return {v for k, v in toks[i + 1:j] if k == 'id'}, j + 1
    return None, i


def free_names(toks):
    """맨 바깥 깊이에서 선언된 이름은 따로(top_decls) 다루고, 그 밖에 함수 인자·블록 안 선언을 빼고 남는 '바깥 이름'들. 못 읽으면 None"""
    m = _match(toks)
    if m is None:
        return None
    n = len(toks)
    binds = []  # (시작, 끝, 이름들)
    # 블록 범위: 각 '{' 위치 → 닫는 '}' ; 깊이 0 은 줄 전체
    def enclosing_block(i):
        best = (0, n)
        for a, b in blocks:
            if a < i < b and b - a < best[1] - best[0]:
                best = (a, b)
        return best
    blocks = [(i, m[i]) for i, (k, v) in enumerate(toks) if k == 'p' and v == '{']
    for i, (k, v) in enumerate(toks):
        if k == 'p' and v == '=>':
            if i == 0:
                return None
            if toks[i - 1][0] == 'id':
                ps = {toks[i - 1][1]}; a = i - 1
            elif toks[i - 1] == ('p', ')'):
                a = m[i - 1]
                inner = toks[a + 1:i - 1]
                if any(t == ('p', '=') for t in inner):
                    return None       # 기본값 있는 인자: 다루지 않음
                ps = {vv for kk, vv in inner if kk == 'id'}
            else:
                return None
            b = (m[i + 1] + 1) if i + 1 < n and toks[i + 1] == ('p', '{') else _expr_end(toks, m, i + 1)
            binds.append((a, b, ps))
        elif k == 'id' and v == 'function':
            j = i + 1
            if j < n and toks[j][0] == 'id':
                j += 1
            if j >= n or toks[j] != ('p', '('):
                return None
            c = m[j]
            inner = toks[j + 1:c]
            if any(t == ('p', '=') for t in inner):
                return None
            ps = {vv for kk, vv in inner if kk == 'id'}
            if c + 1 >= n or toks[c + 1] != ('p', '{'):
                return None
            binds.append((j, m[c + 1] + 1, ps))
        elif k == 'id' and v in ('const', 'let', 'var'):
            a, b = enclosing_block(i)
            if (a, b) == (0, n):
                # 맨 바깥 선언은 top_decls 가 맡음. 단 for(let …) 은 아래에서
                if not (i >= 2 and toks[i - 1] == ('p', '(') and toks[i - 2] == ('id', 'for')):
                    continue
            if i >= 2 and toks[i - 1] == ('p', '(') and toks[i - 2] == ('id', 'for'):
                po = i - 1; pc = m[po]
                names = set(); j = i + 1
                while j < pc:
                    ids, j2 = _pattern_ids(toks, m, j)
                    if ids is None:
                        return None
                    names |= ids
                    e = _expr_end(toks, m, j2)
                    if e < pc and toks[e] == ('p', ','):
                        j = e + 1; continue
                    break
                binds.append((po, _stmt_end(toks, m, pc + 1), names))
                continue
            names = set(); j = i + 1
            while j < n:
                ids, j2 = _pattern_ids(toks, m, j)
                if ids is None:
                    return None
                names |= ids
                e = _expr_end(toks, m, j2)
                if e < n and toks[e] == ('p', ','):
                    j = e + 1; continue
                break
            binds.append((i, b, names))
        elif k == 'id' and v == 'catch':
            if i + 1 < n and toks[i + 1] == ('p', '('):
                c = m[i + 1]
                ps = {vv for kk, vv in toks[i + 2:c] if kk == 'id'}
                if c + 1 < n and toks[c + 1] == ('p', '{'):
                    binds.append((i, m[c + 1] + 1, ps))
        elif k == 'id' and v in ('class', 'label'):
            return None
    free = set()
    for i, (k, v) in enumerate(toks):
        if k != 'id' or v in KW:
            continue
        pv = toks[i - 1][1] if i else None
        nx = toks[i + 1][1] if i + 1 < n else None
        if pv in ('.', '?.'):
            continue
        if nx == ':' and pv in ('{', ','):
            continue
        if any(a <= i < b and v in ns for a, b, ns in binds):
            continue
        free.add(v)
    return free


# ---------------- 2) 계산기 엔진 스크립트 ----------------
# (가) 수학 줄(MATH_A·B) → 공용 window.__hlm
# (나) 페이지 앞부분의 '도우미 줄 묶음'(숫자 읽기·표기·번역 표 등): 같은 줄이 같은 순서로 SEG_MIN 쪽 이상에 있으면
#      공용 파일에 함수(공장)로 넣고, 페이지에는 const {이름들}=window.__hlf.s<해시>(); 한 줄만 둔다.
#      묶음이 바깥(페이지) 이름을 하나라도 쓰면 그 쪽에서는 빼지 않음 — 그래서 함수 안에서도 뜻이 같다.
SEG_MIN = int(os.environ.get('HLM_SEG_MIN', 30))
SEG_BYTES = 300
PROP_ASSIGN = re.compile(r'^([A-Za-z_$][\w$]*)(?:\.[A-Za-z_$][\w$]*)+=(?!=)')


def math_apply(lines, rmA, rmB):
    """수학 줄 빼기: 바뀐 줄 목록과 뺀 이름 목록(없으면 None)"""
    if not rmA:
        return lines, None
    have = set(lines)
    if not all(ln in have for ln in rmA):
        return lines, None
    allm = {a for a, _ in MATH_A + MATH_B}
    for ln in lines:
        m = re.match(r'const ([\w$]+)=', ln)
        if m and m.group(1) in allm and ln not in rmA and ln not in rmB:
            return lines, None        # 같은 이름을 다른 글자로 정의한 쪽: 손대지 않음
    names = []
    for ln in lines:
        if ln in rmA or ln in rmB:
            names += rmA.get(ln) or rmB.get(ln)
    new = []; placed = False
    for ln in lines:
        if ln in rmA or ln in rmB:
            if not placed:
                new.append('const {%s}=window.__hlm;' % ','.join(names)); placed = True
            continue
        new.append(ln)
    return new, names


_mov_cache = {}


def _more_after_semi(tk):
    d = 0
    for k, (kind, v) in enumerate(tk):
        if kind == 'p' and v in '([{':
            d += 1
        elif kind == 'p' and v in ')]}':
            d -= 1
        elif kind == 'p' and v == ';' and d == 0 and k + 1 < len(tk):
            return True
    return False


def movable(ln):
    """도우미 묶음에 넣어도 되는 줄: 맨 앞 const 선언(구조 분해 아님) 또는 속성 넣기(F.g=…)"""
    r = _mov_cache.get(ln)
    if r is not None:
        return r
    r = False
    if (ln.startswith('const ') and not ln.startswith('const {')) or PROP_ASSIGN.match(ln):
        if not re.search(r'\b(?:this|arguments|eval|with|await|yield|import)\b', ln):
            tk = tokens(ln)
            if tk is not None:
                if ln.startswith('const '):
                    r = top_decls(tk) is not None and len(top_decls(tk)) > 0
                else:
                    r = not _more_after_semi(tk)   # 'F.g=…;const x=…' 처럼 뒤에 다른 문장이 붙은 줄은 빼지 않음
    _mov_cache[ln] = r
    return r


def runs(lines, lc):
    out = []; cur = []
    for k, ln in enumerate(lines + [None]):
        if ln is not None and lc.get(ln, 0) >= SEG_MIN and movable(ln):
            cur.append(k)
        else:
            if cur:
                out.append((cur[0], cur[-1] + 1))
            cur = []
    return out


_seg_info = {}


def seg_info(seg):
    """묶음이 선언하는 이름, 쓰는 이름(바깥 이름 확인용). 못 쓰는 묶음이면 None"""
    if seg in _seg_info:
        return _seg_info[seg]
    decl = []; used = set(); ok = True
    for ln in seg:
        tk = tokens(ln)
        if tk is None:
            ok = False; break
        fr = free_names(tk)
        if fr is None:
            ok = False; break
        used |= fr
        if ln.startswith('const '):
            d = top_decls(tk)
            if not d:
                ok = False; break
            decl += d
        else:
            base = PROP_ASSIGN.match(ln).group(1)
            if base not in decl:          # 묶음 밖 물건을 고치는 줄은 안 됨
                ok = False; break
    r = (decl, used - set(decl)) if ok and len(set(decl)) == len(decl) else None
    _seg_info[seg] = r
    return r


def page_lang(t):
    m = re.search(r'<html\b[^>]*\blang="([A-Za-z-]+)"', t[:3000])
    return (m.group(1).lower() if m else 'x')


def main():
    files = sorted(html_files())
    # ---------- 1차: 같은 덩어리·수학 줄 세기 ----------
    cnt = Counter()
    canon = {}
    linecnt = Counter()
    want = {a for a, _ in MATH_A + MATH_B}
    engines = []                      # (파일 번호, 언어, 본문)
    for fi, fp in enumerate(files):
        t = open(fp, encoding='utf-8', errors='surrogateescape').read()
        lang = None
        for mm in BLOCK.finditer(t):
            tag, attrs, body = mm.group(1).lower(), mm.group(2), mm.group(3)
            if tag == 'script' and not attrs.strip() and body.lstrip().startswith(ENG):
                for ln in body.split('\n'):
                    m = re.match(r'const ([\w$]+)=', ln)
                    if m and m.group(1) in want:
                        linecnt[ln] += 1
                lang = lang or page_lang(t)
                engines.append((lang, body))
            if len(body) < MIN_BLOCK:
                continue
            if tag == 'style':
                if not ATTR_OK_STYLE.match(attrs) or not css_portable(body):
                    continue
            elif not ATTR_OK_SCRIPT.match(attrs) or not js_portable(body):
                continue
            cnt[(tag, body)] += 1
    for ln, c in linecnt.most_common():
        canon.setdefault(re.match(r'const ([\w$]+)=', ln).group(1), ln)
    shared = {k for k, v in cnt.items() if v >= MIN_COUNT}
    math_ok = all(a in canon for a, _ in MATH_A)
    rmA = {canon[a]: ns.split() for a, ns in MATH_A} if math_ok else {}
    rmB = {canon[a]: ns.split() for a, ns in MATH_B if a in canon} if math_ok else {}
    # 도우미 묶음 고르기 (공용 덩어리로 통째 빠지는 엔진은 제외)
    lc = Counter(); post = []
    for lang, body in engines:
        if ('script', body) in shared:
            continue
        L, _ = math_apply(body.split('\n'), rmA, rmB)
        post.append((lang, L))
        for ln in set(L):
            lc[ln] += 1
    segc = Counter(); seg_langs = {}
    for lang, L in post:
        for a, b in runs(L, lc):
            seg = tuple(L[a:b])
            segc[seg] += 1
            seg_langs.setdefault(seg, set()).add(lang)
    chosen = {}
    for seg, c in segc.items():
        if c >= SEG_MIN and sum(len(x) + 1 for x in seg) >= SEG_BYTES and seg_info(seg):
            chosen[seg] = 's' + h12('\n'.join(seg))
    del post, engines
    # 언어별 엔진 공용 파일: 수학 + 그 언어 쪽이 쓰는 도우미 묶음
    if not DRY:
        os.makedirs(os.path.join(OUT or ROOT, SH), exist_ok=True)
    href = {}
    for (tag, body) in shared:
        content = css_min(body) if tag == 'style' else body
        name = ('s-%s.css' if tag == 'style' else 'j-%s.js') % h12(content)
        href[(tag, body)] = '/%s/%s' % (SH, name)
        if not DRY:
            open(wpath(os.path.join(SH, name)), 'w', encoding='utf-8', errors='surrogateescape').write(content)
    math_body = ''
    if math_ok:
        lines = [canon[a] for a, _ in MATH_A] + [canon[a] for a, _ in MATH_B if a in canon]
        allnames = [x for a, ns in MATH_A + MATH_B if a in canon for x in ns.split()]
        math_body = "(function(){'use strict';\n" + '\n'.join(lines) + '\nwindow.__hlm={%s};\n})();\n' % ','.join(allnames)
    langs = sorted({l for seg in chosen for l in seg_langs[seg]} | ({'x'} if math_ok else set()))
    eng_src = {}
    for lang in langs:
        parts = [math_body, 'window.__hlf=window.__hlf||{};\n']
        for seg, sid in sorted(chosen.items(), key=lambda x: x[1]):
            if lang in seg_langs[seg]:
                decl, _ = seg_info(seg)
                parts.append("window.__hlf.%s=function(){'use strict';\n%s\nreturn {%s};};\n" % (sid, '\n'.join(seg), ','.join(decl)))
        content = ''.join(parts)
        eng_src[lang] = '/%s/e-%s-%s.js' % (SH, re.sub(r'[^a-z0-9-]', '', lang), h12(content))
        if not DRY:
            open(wpath(eng_src[lang].lstrip('/')), 'w', encoding='utf-8').write(content)

    st = Counter()
    tot0 = tot1 = 0
    n_pre = n_math = n_seg = n_chg = 0
    for fp in files:
        t = open(fp, encoding='utf-8', errors='surrogateescape').read()
        b0 = len(t.encode('utf-8', 'surrogateescape'))
        pre_page = bool(PRE_CSS.search(t))
        lang = page_lang(t)
        flags = Counter()

        def rep(mm):
            whole = mm.group(0)
            tag, attrs, body = mm.group(1).lower(), mm.group(2), mm.group(3)
            k = (tag, body)
            if k in href and not inside_foreign(t, mm.start()):
                ida = re.search(r'id="([\w-]+)"', attrs)
                med = re.search(r'media="([^"]*)"', attrs)
                if tag == 'style':
                    r = '<link rel="stylesheet" href="%s"%s%s>' % (href[k], ' id="%s"' % ida.group(1) if ida else '', ' media="%s"' % med.group(1) if med else '')
                else:
                    r = '<script src="%s"%s></script>' % (href[k], ' id="%s"' % ida.group(1) if ida else '')
                st[tag + ' 공용 파일로'] += len(whole) - len(r)
                return r
            if tag == 'style':
                if inside_foreign(t, mm.start()) or (attrs.strip() and not ATTR_OK_STYLE.match(attrs)):
                    return whole
                nb = css_min(body)
                if len(nb) >= len(body):
                    return whole
                st['css 공백·주석'] += len(body) - len(nb)
                return '<style%s>%s</style>' % (attrs, nb)
            if tag == 'script' and not attrs.strip() and body.lstrip().startswith(ENG) and not inside_foreign(t, mm.start()):
                L0 = body.split('\n')
                L, mnames = math_apply(L0, rmA, rmB)
                # 도우미 묶음
                segs = [(a, b) for a, b in runs(L, lc) if tuple(L[a:b]) in chosen and lang in seg_langs[tuple(L[a:b])]]
                done = []
                if segs:
                    for a, b in segs:
                        seg = tuple(L[a:b])
                        decl, used = seg_info(seg)
                        rest = '\n'.join(L[:a] + L[b:])
                        if used & all_decls(rest):
                            continue                  # 묶음이 페이지 이름을 씀: 그대로 둠
                        done.append((a, b, seg))
                if mnames is None and not done:
                    return whole
                for a, b, seg in sorted(done, reverse=True):
                    decl, _ = seg_info(seg)
                    L = L[:a] + ['const {%s}=window.__hlf.%s();' % (','.join(decl), chosen[seg])] + L[b:]
                nb = '\n'.join(L)
                src = eng_src.get(lang) or eng_src.get('x')
                if src is None or (done and lang not in eng_src):
                    return whole
                r = '<script src="%s"></script><script>%s</script>' % (src, nb)
                st['엔진 수학 줄 + 도우미 묶음'] += len(whole) - len(r)
                if mnames is not None:
                    flags['math'] += 1
                if done:
                    flags['seg'] += 1
                return r
            return whole

        t2 = BLOCK.sub(rep, t)
        if '<svg' in t2:
            t2 = outside_blocks(t2, lambda seg: SVG.sub(lambda m: svg_min(m.group(0), st), seg) if '<svg' in seg else seg)
        n_math += bool(flags['math']); n_seg += bool(flags['seg'])
        b_mid = len(t2.encode('utf-8', 'surrogateescape'))
        t3 = text_min(t2, not pre_page, st)
        n_pre += pre_page
        b1 = len(t3.encode('utf-8', 'surrogateescape'))
        st['태그 밖 공백·주석'] += b_mid - b1
        tot0 += b0; tot1 += b1
        if t3 != t:
            n_chg += 1
            if not DRY and (ONLY is None or os.path.relpath(fp, ROOT) in ONLY):
                open(wpath(os.path.relpath(fp, ROOT)) if OUT else fp, 'w', encoding='utf-8', errors='surrogateescape').write(t3)
    print('html %d쪽: %.1f MB -> %.1f MB (-%.1f MB), 바뀐 쪽 %d, 공백 건너뛴 쪽(white-space:pre) %d' % (len(files), tot0 / 1e6, tot1 / 1e6, (tot0 - tot1) / 1e6, n_chg, n_pre))
    print('공용 덩어리 %d개 (style %d, script %d) / 수학 줄 뺀 쪽 %d / 도우미 묶음 %d종, 뺀 쪽 %d / 엔진 공용 파일 %d개' % (
        len(shared), sum(1 for k in shared if k[0] == 'style'), sum(1 for k in shared if k[0] == 'script'), n_math, len(chosen), n_seg, len(eng_src)))
    for k, v in st.items():
        print('  %s: -%.2f MB' % (k, v / 1e6))
    og_unused()


def og_unused():
    od = os.path.join(ROOT, 'assets', 'og')
    if not os.path.isdir(od):
        return
    pngs = {f for f in os.listdir(od) if f.endswith('.png')}
    used = set()
    R = re.compile(r'assets/og/([A-Za-z0-9._%-]+\.png)')
    for dp, dn, fn in os.walk(ROOT):
        for f in fn:
            if f.endswith(('.html', '.xml', '.json', '.js', '.css', '.webmanifest', '.txt', '.svg')):
                try:
                    s = open(os.path.join(dp, f), encoding='utf-8', errors='ignore').read()
                except OSError:
                    continue
                if 'og/' in s:
                    used.update(R.findall(s))
                    # 'og/' + 이름 처럼 이어 붙이는 코드가 있으면 지우지 않음
                    if re.search(r'og/[\'"]\s*\+|og/\$\{', s):
                        print('og 그림 이름을 코드로 만드는 파일이 있어 지우지 않음:', os.path.relpath(os.path.join(dp, f), ROOT))
                        return
    un = sorted(pngs - used)
    sz = sum(os.path.getsize(os.path.join(od, f)) for f in un)
    print('안 쓰는 og 그림 %d/%d개: -%.1f MB' % (len(un), len(pngs), sz / 1e6))
    if not DRY and not OUT:
        for f in un:
            os.remove(os.path.join(od, f))


if __name__ == '__main__':
    main()
