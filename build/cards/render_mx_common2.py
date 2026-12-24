"""scenes_mx_common2 카드 3장만 (둘째 묶음, 2026-12-24) 그리고, card_images.json·card_alt.json 에 멕시코 열쇠 3개만 더함(쓰기 직전에 다시 읽음 — 다른 담당이 동시에 고침)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render as R
import scenes_mx_common2 as S
items, add = [], {}
for url, key, fn in S.SCENES:
    svg = fn(); assert '<text' not in svg
    op, size, q, im = R.render(key, svg); items.append((key, im)); add[url] = f'/assets/cards/{key}.webp'
    print(key, size // 1024, 'KB q', q)
R.sheet(items, S.SHEET, cols=S.COLS)
RD = os.path.join(R.ROOT, 'build', 'redesign')
for fn, vals, srt in (('card_images.json', add, True), ('card_alt.json', S.ALT, False)):
    p = os.path.join(RD, fn)
    cur = json.load(open(p, encoding='utf-8'))
    before = dict(cur)
    cur.update(vals)
    assert all(cur[k] == v for k, v in before.items() if k not in vals)
    json.dump(cur, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=srt)
    print(fn, len(before), '->', len(cur))
