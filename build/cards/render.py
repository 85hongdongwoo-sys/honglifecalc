"""Render SVG scene sources -> WebP cards + mapping + contact sheet.
usage: python3 render.py <scenes_module> [...]"""
import importlib, json, os, subprocess, sys, io
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(HERE, "src")
OUT = os.path.join(ROOT, "overlay", "assets", "cards")
MAP = os.path.join(ROOT, "build", "redesign", "card_images.json")
os.makedirs(SRC, exist_ok=True); os.makedirs(OUT, exist_ok=True); os.makedirs(os.path.dirname(MAP), exist_ok=True)


def render(key, svg):
    sp = os.path.join(SRC, key + ".svg")
    open(sp, "w").write(svg)
    png = subprocess.run(["rsvg-convert", "-w", "800", "-h", "450", sp], capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(png)).convert("RGB")
    op = os.path.join(OUT, key + ".webp")
    q = 80
    while True:
        im.save(op, "WEBP", quality=q, method=6)
        if os.path.getsize(op) <= 40 * 1024 or q <= 50:
            break
        q -= 5
    return op, os.path.getsize(op), q, im


def sheet(items, path, cols=5):
    tw, th, pad = 320, 180, 8
    rows = (len(items) + cols - 1) // cols
    S = Image.new("RGB", (cols * (tw + pad) + pad, rows * (th + pad + 16) + pad), "white")
    d = ImageDraw.Draw(S)
    for i, (key, im) in enumerate(items):
        r, c = divmod(i, cols)
        x, y = pad + c * (tw + pad), pad + r * (th + pad + 16)
        S.paste(im.resize((tw, th), Image.LANCZOS), (x, y))
        d.text((x + 2, y + th + 2), key[:48], fill=(60, 60, 90))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    S.save(path)


if __name__ == "__main__":
    mapping = json.load(open(MAP)) if os.path.exists(MAP) else {}
    for modname in sys.argv[1:]:
        mod = importlib.import_module(modname)
        items = []
        for url, key, fn in mod.SCENES:
            svg = fn()
            assert "<text" not in svg
            op, size, q, im = render(key, svg)
            mapping[url] = f"/assets/cards/{key}.webp"
            items.append((key, im))
            print(f"{key}: {size//1024}KB q{q}")
        sheet(items, mod.SHEET, cols=getattr(mod, "COLS", 5))
        print("sheet", mod.SHEET, len(items))
    json.dump(mapping, open(MAP, "w"), ensure_ascii=False, indent=1, sort_keys=True)
    print("mapping entries", len(mapping))
