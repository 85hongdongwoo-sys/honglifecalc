"""1200×630 og images for the ID-photo pages (site card style, abstract silhouettes, no faces/logos).
Output: overlay/assets/og/id-pas-foto.png, overlay/assets/og/jp-shomei-shashin.png"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'overlay', 'assets', 'og')
INTER = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
INTER_M = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
CJK_B = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
CJK_R = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'


def font(path, size):
    return ImageFont.truetype(path, size, index=0) if path.endswith('.ttc') else ImageFont.truetype(path, size)


def photo(im, x, y, w, h, bg):
    """one ID photo, clipped to its frame"""
    t = Image.new('RGB', (w, h), bg)
    d = ImageDraw.Draw(t)
    cx = w / 2
    d.ellipse([cx - w * 0.40, h * 0.70, cx + w * 0.40, h * 1.35], fill='#2B3A55')            # shoulders
    d.rounded_rectangle([cx - w * 0.09, h * 0.52, cx + w * 0.09, h * 0.76], 8, fill='#D9B49A')  # neck
    d.ellipse([cx - w * 0.21, h * 0.20, cx + w * 0.21, h * 0.62], fill='#E2BFA4')               # head, no features
    d.chord([cx - w * 0.23, h * 0.16, cx + w * 0.23, h * 0.50], 180, 360, fill='#2A221E')       # hair
    im.paste(t, (x, y))
    ImageDraw.Draw(im).rectangle([x, y, x + w - 1, y + h - 1], outline='#C9CED8', width=2)


def card(path, chip, title, sub, foot, fonts):
    fb, fm = fonts
    im = Image.new('RGB', (1200, 630), '#24461C')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([45, 45, 1155, 585], 26, fill='#C9A04A')
    d.rounded_rectangle([45, 55, 1155, 585], 26, fill='#FFFFFF')
    f_chip, f_t, f_s, f_f = font(fb, 26), font(fb, 62), font(fm, 30), font(fb, 24)
    tw = d.textlength(chip, font=f_chip)
    d.rounded_rectangle([105, 128, 105 + tw + 40, 174], 23, fill='#E6F4EA')
    d.text((125, 151), chip, font=f_chip, fill='#0F6B3A', anchor='lm')
    y = 205
    for line in title:
        d.text((105, y), line, font=f_t, fill='#12305C', features=['-calt']); y += 76
    y += 14
    for line in sub:
        d.text((105, y), line, font=f_s, fill='#3B4A63'); y += 42
    d.text((105, 500), foot, font=f_f, fill='#8A96AA')
    # right: three ID photos on different backgrounds
    photo(im, 735, 150, 150, 200, '#D2232A')
    photo(im, 905, 150, 150, 200, '#1D5FB4')
    photo(im, 820, 368, 150, 200, '#F4F5F7')
    im.save(path, optimize=True)
    print(path)


os.makedirs(OUT, exist_ok=True)
card(os.path.join(OUT, 'id-pas-foto.png'), 'Gratis · foto tidak diunggah', ['Pas Foto Online', '2x3, 3x4, 4x6'],
     ['Ganti background merah, biru, putih', 'Simpan JPG · cetak 4R dan A4'], 'Hong Life Calculators · honglifecalc.com', (INTER, INTER_M))
card(os.path.join(OUT, 'jp-shomei-shashin.png'), '無料・写真は送信しません', ['証明写真 作成ツール'],
     ['履歴書30×40・パスポート35×45mm', '背景色の変更・L判コンビニ印刷用'], 'Hong Life 計算ツール · honglifecalc.com', (CJK_B, CJK_R))
