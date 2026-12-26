"""문항별 해설 (2026-12-25) — 홍라이프 도구 기출 해설과 같은 방식·같은 모양.
자료: build/exams/haeseol/<cc>/<slug>.json  {"made":날짜, "rounds": {'연도|회차 label_local': [ {n, answer, area, why, wrong{보기:글}, key[], summary} … ]}}
      정답을 모르는 상태로 풀어 공식 정답과 같은 답을 낸 문항만 들어 있다(build/exams/haeseol_merge.py 가 걸러 넣음).
화면: 회차 쪽 정답표 번호를 누르면 그 문항 해설이 펼쳐진다. 풀기 창 채점 결과의 '틀린 문항' 번호도 해설로 이어진다.
글자는 언어마다 T_ 에. 언어가 없으면 해설을 넣지 않는다(다른 나라 말이 섞이지 않게)."""
import json, os
from html import escape as esc

HERE = os.path.dirname(os.path.abspath(__file__))
HDIR = os.path.join(os.path.dirname(HERE), 'exams', 'haeseol')
_c, _s = {}, {}

T_ = {
    'ja': dict(h='問題ごとの解説', q='問{n}', a='正答 {a}', why='{a}が正解の理由', wrong='ほかの選択肢', summ='ひとことまとめ', cnt='{k} / {n}問', hint='番号を押すと正答と解説',
               note='上の正答一覧で番号を押すと、その問題の解説が開きます。解説はAIが正答を知らない状態で先に解き、公式の正答と同じ答えになった問題だけを載せています。公式の解説ではありません。まちがいを見つけたら{c}からお知らせください。すぐに直します。', c='お問い合わせ', mark='解説', same='ほかの冊子では'),
    'en': dict(h='Answer explanations', q='Question {n}', a='Answer {a}', why='Why {a} is right', wrong='The other choices', summ='In one line', cnt='{k} of {n} questions', hint='Tap a number for the answer and explanation',
               note='Tap a number in the answer map above to open its explanation. An AI solved each question without seeing the key, and only questions where it reached the official answer are explained here. These are not official explanations. Spotted a mistake? {c} and we will fix it.', c='Tell us', mark='why', same='Same question in other booklets —'),
    'pt': dict(h='Resolução comentada', q='Questão {n}', a='Gabarito {a}', why='Por que é {a}', wrong='As outras alternativas', summ='Em uma linha', cnt='{k} de {n} questões', hint='Toque no número para ver gabarito e comentário',
               note='Toque em um número do mapa de gabarito acima para abrir o comentário da questão. Uma IA resolveu cada questão sem ver o gabarito, e aqui só entram as questões em que ela chegou à resposta oficial. Não são comentários oficiais. Achou um erro? {c} que a gente corrige.', c='Avise', mark='comentário', same='Mesma questão em outros cadernos —'),
}


def tone(e):
    """정답표·해설 바탕색 — 시험마다 다르게(파란 바탕만 쓰지 않기, 사용자 요청 2026-12-26). hsw 먹색 · hsp 자두 · hst 짙은 청록 · hsr 와인"""
    return ('hsw', 'hsp', 'hst', 'hsr')[sum(map(ord, e['slug'])) % 4]


def load(cc, slug):
    k = (cc, slug)
    if k not in _c:
        p = os.path.join(HDIR, cc, slug + '.json')
        d = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
        _c[k] = d.get('rounds', {})
        _s[k] = d.get('same', {})  # 색·번호만 다른 책자: {'연도|회차': {'of': 바탕 회차, 'map': {번호: 바탕 번호}}} — 해설은 바탕 책자에 한 번만 싣는다
    return _c[k]


def key(r):
    return '%s|%s' % (r.get('year'), r.get('label_local'))


def same(D, e, r):
    load(D['cc'], e['slug'])
    return _s[(D['cc'], e['slug'])].get(key(r)) or {}


def tx(D):
    return T_.get((D.get('lang') or '')[:2])


def items(D, e, r):
    return (load(D['cc'], e['slug']).get('%s|%s' % (r.get('year'), r.get('label_local'))) or []) if tx(D) else []


def nums(D, e, r):
    return sorted({x['n'] for x in items(D, e, r)} | (set(map(int, same(D, e, r).get('map') or {})) if tx(D) else set()))


LANG = {'ingles': 'Inglês', 'espanhol': 'Espanhol'}


def body(t, x):
    a = esc(x['answer'].replace('|', '/'))
    w = ''.join('<li><b>%s</b> %s</li>' % (esc(k), esc(v)) for k, v in (x.get('wrong') or {}).items() if v and k not in x['answer'].split('|'))
    return '<p><b>%s</b><br>%s</p>%s%s%s' % (
        esc(t['why']).format(a=a), esc(x['why']), ('<p><b>%s</b></p><ul>%s</ul>' % (esc(t['wrong']), w)) if w else '',
        ('<p><b>%s</b><br>%s</p>' % (esc(t['summ']), esc(x['summary']))) if x.get('summary') else '',
        ('<div class="hs-k">%s</div>' % ''.join('<span>%s</span>' % esc(k) for k in x['key'][:4])) if x.get('key') else '')


def section(D, e, pg, contact='/contact.html'):
    t = tx(D)
    if not t:
        return ''
    out = []
    al = {}  # 바탕 회차·번호 → [(다른 책자 순서, 책자 이름, 그 번호)]
    for ri, (cad, r) in enumerate(pg['rounds']):
        sm = same(D, e, r)
        for q, n in (sm.get('map') or {}).items():
            al.setdefault((sm['of'], n), []).append((ri, cad, int(q)))
    for ri, (cad, r) in enumerate(pg['rounds']):
        its = items(D, e, r)
        if not its:
            continue
        s = r.get('sections') or []
        n = (s[-1]['to'] - s[0]['from'] + 1) if s else len(r.get('key') or [])
        out.append('<h3 class="hs-sub">%s <small>%s</small></h3>' % (esc(cad or t['h']), esc('%d–%d · Inglês/Espanhol' % (its[0]['n'], its[-1]['n']) if same(D, e, r).get('map') else t['cnt'].format(k=len(its), n=n))))
        for x in its:
            alt = x.get('alt') or {}  # 외국어를 고르는 문항(ENEM 1~5): 같은 번호의 다른 언어 해설을 한 칸에 함께
            a = esc(x['answer'].replace('|', '/'))
            if alt:
                a = ' · '.join('%s %s' % (esc(LANG[k]), esc(y['answer'])) for k, y in [(x['lang'], x)] + sorted(alt.items()))
            al_k = al.get((key(r), x['n']), [])
            sm = ''.join('<i id="hs-%d-%d"></i>' % (q[0], q[2]) for q in al_k) + (
                '<p class="hs-same">%s</p>' % esc(t['same'] + ' ' + ' · '.join('%s: %d' % (q[1], q[2]) for q in al_k)) if al_k else '')
            bd = body(t, x) if not alt else ''.join('<p class="hs-lang">%s</p>%s' % (esc(LANG[k]), body(t, y)) for k, y in [(x['lang'], x)] + sorted(alt.items()))
            out.append('<details class="hs-q" id="hs-%d-%d"><summary><b>%s</b><span class="hs-a">%s</span>%s</summary><div class="hs-b">%s%s</div></details>' % (
                ri, x['n'], esc(t['q'].format(n=x['n'])), esc(t['a']).format(a=a), ('<span class="hs-ar">%s</span>' % esc(x['area'])) if x.get('area') and not alt else '', bd, sm))
    if not out:
        return ''
    return '<section class="cardx hs-sec %s" id="hs"><h2>%s</h2><p class="hs-note">%s</p>%s</section>' % (
        tone(e), esc(t['h']), esc(t['note']).replace('{c}', '<a href="%s">%s</a>' % (contact, esc(t['c']))), ''.join(out))
