"""영어 공용(/en/) 카드 그림 그리기 (2026-12-27). card_images.json 은 건드리지 않음 — 짝은 build/redesign/data/_make_en.py 가 정함."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render, scenes_en  # noqa

items = []
for url, key, fn in scenes_en.SCENES:
    svg = fn()
    assert '<text' not in svg
    op, size, q, im = render.render(key, svg)
    items.append((key, im))
    print('%s: %d KB q%d' % (key, size // 1024, q))
render.sheet(items, scenes_en.SHEET, cols=4)
