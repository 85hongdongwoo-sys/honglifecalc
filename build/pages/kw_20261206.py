"""Weekly Search Console keyword pass (2026-12-06).
Answers queries the pages were shown for but did not answer:
- en/home/time-calculator.html: "30 minutes after 5:48", "12:16 plus 30", "30 minutes before 2:15", "7:43 / 3:45 plus 30 minutes"
- es/calculadora-jubilacion.html: "cuanto cobrare cuando me jubile", "tabla para calcular las pensiones"
- zh/age-calculator.html: "查自己的周岁", "2007年8月今年几周岁" (queries Google sent to the old honglife.co.kr address that now moves here)
Numbers come from each page's own formula (comments below). Writes overlay/<path>.
Run: HL_ORIG=/tmp/hl_orig python3 build/pages/kw_20261206.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kw_20261122 as k
from enrich_lib import TOP_CSS

MARK = '<!--kw1206-->'


def load(path):
    ov = os.path.join(k.OUT, path)
    src = ov if os.path.exists(ov) else os.path.join(k.ORIG, path)
    s = open(src, encoding='utf-8').read()
    return None if MARK in s else s


def top(by, toc, toc_title):
    """Byline + table of contents, same markup/CSS as enrich_lib.add_top."""
    return (MARK + '<!--hl:deep--><div class="hl-by">' + ''.join(f'<span>{a} <b>{b}</b></span>' for a, b in by) + '</div>'
            f'<details class="card hl-toc" open><summary>{toc_title}</summary><ol>'
            + ''.join(f'<li><a href="#{i}">{n}</a></li>' for i, n in toc) + '</ol></details>')


def put_top(s, html, before):
    assert '<!--hl:deep-->' not in s
    s = k.ins_before(s, before, html)
    if 'id="hl-deep-css"' not in s:
        s = s.replace('</head>', TOP_CSS + '</head>', 1)
    return s


def rep(s, a, b):
    assert a in s, a
    return s.replace(a, b, 1)


# ---------- 1. EN time calculator
# page formula: seconds = h*3600 + m*60 + s; A + B (or A - B); result back to h:mm:ss.
# 5:48 + 0:30 = 6:18 ; 12:16 + 0:30 = 12:46 ; 12:48 + 0:30 = 13:18 (1:18 on a 12-hour clock)
# 7:43 + 0:30 = 8:13 ; 3:45 + 0:30 = 4:15 ; 2:15 - 0:30 = 1:45
def en_time():
    p = 'en/home/time-calculator.html'
    s = load(p)
    if s is None: return
    s = k.head(s, None, 'Add or subtract hours, minutes and seconds: 2:45:30 + 1:20:45 = 4:06:15, and 30 minutes after 5:48 is 6:18. Shows decimal hours and minutes too.')
    s = rep(s, '<h3>How it is calculated</h3><p>Seconds = hours',
            '<h3 id="how">How it is calculated</h3><p>Seconds = hours')
    s = rep(s, '<h3>Frequently asked questions</h3><h4 class="q">How do I convert 2 hours 45',
            '<h3 id="faq">Frequently asked questions</h3><h4 class="q">How do I convert 2 hours 45')
    s = rep(s, '<li>Treating a clock time such as 23:00 + 2:00 as a time of day; this tool works with durations.</li>',
            '<li>Forgetting to take away 24 when a clock time goes past midnight: 23:00 + 2:00 shows 25:00, which is 1:00 the next day.</li>')
    rows = [['5:48', '+ 30 min', '<b>6:18</b>'],
            ['12:16', '+ 30 min', '<b>12:46</b>'],
            ['12:48', '+ 30 min', '<span><b>1:18</b> (13:18 on a 24-hour clock)</span>'],
            ['7:43', '+ 30 min', '<b>8:13</b>'],
            ['3:45', '+ 30 min', '<b>4:15</b>'],
            ['2:15', '− 30 min', '<b>1:45</b>']]
    sec = ('<h3 id="clock">What time is 30 minutes after (or before) a clock time?</h3>'
           '<p>Quick answer: 30 minutes after 5:48 is <b>6:18</b>. Add 30 to the minutes. If the minutes go past 59, take away 60 and add 1 to the hour.</p>'
           + k.tbl(['Clock time', 'Change', 'New time'], rows) +
           '<p>To do it with this calculator, type the clock time as Time A (for example 5:48), choose A + B, and type 0:30 as Time B. '
           'The result, 6:18:00, is the new time. To go back in time, choose A − B instead.</p>'
           '<p>The calculator counts hours past 12, so 12:48 + 0:30 shows 13:18:00. On a 12-hour clock, take away 12 to get 1:18. '
           'Past midnight, take away 24: 23:50 + 0:30 shows 24:20:00, which is 0:20 (12:20 am) the next day.</p>')
    s = k.ins_before(s, '<h3 id="faq">', sec)
    faq = [('What time is 30 minutes after 5:48?',
            '6:18. 48 + 30 = 78 minutes, which is 1 hour and 18 minutes, so the hour goes from 5 to 6 and the minutes become 18.'),
           ('What time was it 30 minutes before 2:15?',
            '1:45. You cannot take 30 from 15, so borrow 1 hour (60 minutes): 75 − 30 = 45 minutes, and the hour goes down from 2 to 1.'),
           ('What is 12:48 plus 30 minutes?',
            '1:18 on a 12-hour clock, or 13:18 on a 24-hour clock. This calculator shows 13:18:00.')]
    s = rep(s, '<p class="src">Sources: BIPM', ''.join(f'<h4 class="q">{q}</h4><p class="a">{a}</p>' for q, a in faq) + '<p class="src">Sources: BIPM')
    s = k.ld_add(s, faq)
    s = put_top(s, top([('By', 'Hong Life Calculators'), ('Checked', 'December 6, 2026'), ('Source', 'BIPM SI Brochure, 9th ed., Table 8')],
                       [('form', 'Add or subtract times'), ('hl-explain', 'How the time calculator works'), ('how', 'How it is calculated'),
                        ('clock', '30 minutes after or before a clock time'), ('faq', 'Frequently asked questions')], 'On this page'),
                '<section class="app">')
    k.save(p, s)


# ---------- 2. ES jubilación
# page formula (calc()): base reguladora = base × 300 ÷ 350; pensión = base reguladora × % (2027: 50 % con 15 años,
# +0,19 % por mes del 1 al 248 y +0,18 % los 16 siguientes), máximo 3.359,60 €.
# % 2027: 15 años 50 · 20 años 61,40 · 25 años 72,80 · 30 años 84,20 · 35 años 95,60 · 37 años 100
def f(x):
    return f'{x:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def pct27(years):
    e = years * 12 - 180
    return min(100, 50 + min(e, 248) * .19 + max(0, min(e - 248, 16)) * .18)


def es_jub():
    p = 'es/calculadora-jubilacion.html'
    s = load(p)
    if s is None: return
    s = k.head(s, 'Calculadora Jubilación 2026-2027: ¿Cuánto Cobraré? Tabla de Pensiones', None)
    s = rep(s, '<article class="card help"><h2>Cómo se calcula la pensión</h2>', '<article class="card help"><h2 id="como">Cómo se calcula la pensión</h2>')
    s = rep(s, '<h2 style="margin-top:22px">FAQ</h2>', '<h2 style="margin-top:22px" id="faq">FAQ</h2>')
    years = [15, 20, 25, 30, 35, 37]
    rows = []
    for b in [1200, 1500, 2000, 2500, 3000, 4000]:
        br = b * 300 / 350
        cells = []
        for y in years:
            v = br * pct27(y) / 100
            cells.append(f(min(v, 3359.60)) + ' €' + (' (tope)' if v > 3359.60 else ''))
        rows.append(['<b>' + f(b).replace(',00', '') + ' €</b>'] + cells)
    assert f(2000 * 300 / 350 * pct27(35) / 100) == '1.638,86'
    tab = k.tbl(['Base media al mes'] + [f'{y} años' for y in years], rows)
    sec = ('<h3 id="tabla">Tabla para calcular tu pensión (jubilación en 2027)</h3>'
           '<p>Respuesta rápida: con una base media de 2.000 € al mes y 35 años cotizados, cobrarías unos <b>1.638,86 € al mes</b> en 14 pagas si te jubilas en 2027.</p>'
           '<p>Busca tu base media en la columna de la izquierda y tus años cotizados arriba. La base media es, más o menos, tu sueldo bruto mensual con las pagas extra repartidas (bruto anual ÷ 12).</p>'
           + tab +
           '<p class="note">Cálculo: base media × 300 ÷ 350 × porcentaje de la tabla de arriba. Son pensiones brutas, antes del IRPF, para la jubilación ordinaria. '
           'Con 4.000 € y 37 años saldrían 3.428,57 €, pero se aplica la pensión máxima de 2026 (3.359,60 €), porque la de 2027 aún no está publicada. '
           'Si tu pensión queda por debajo de la mínima (936,20 € al mes si vives solo), la Seguridad Social puede añadir un complemento a mínimos.</p>')
    s = k.ins_before(s, '<section class="hl-related">', sec)
    faq = [('¿Cuánto cobraré cuando me jubile?',
            'Depende de tu base media y de tus años cotizados. Si te jubilas en 2027: con 1.500 € de base y 30 años cotizados, unos 1.082,57 € al mes en 14 pagas; con 2.500 € y 37 años, 2.142,86 €. Mira la tabla de pensiones de arriba o escribe tus datos en la calculadora.')]
    s = rep(s, '<p class="note">Fuentes verificadas', ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faq) + '<p class="note">Fuentes verificadas')
    s = k.ld_add(s, faq)
    s = put_top(s, top([('Por', 'Hong Life Calculators'), ('Revisado', '6 dic 2026'), ('Fuente', 'LGSS y RDL 3/2026')],
                       [('form', 'Tu vida laboral'), ('como', 'Cómo se calcula la pensión'), ('tabla', 'Tabla para calcular tu pensión'),
                        ('faq', 'Preguntas frecuentes')], 'En esta página'),
                '<section class="app">')
    k.save(p, s)


# ---------- 3. ZH 年龄 (周岁)
# page formula: 周岁 = 计算日年份 − 出生年份，今年生日还没到再减 1。
# 2007年8月出生 → 2026年8月生日后 19 周岁（2026-12-06 时 19 周岁）
def zh_age():
    p = 'zh/age-calculator.html'
    s = load(p)
    if s is None: return
    s = k.head(s, '年龄计算器 — 查自己的周岁，精确到几岁几个月几天',
               '输入出生日期，马上查自己的周岁：几周岁几个月几天、已经活了多少天、离下次生日还有几天。例：2007年8月出生，2026年生日过后满19周岁。')
    s = rep(s, '<section class="card help"><h2>计算方法</h2>', '<section class="card help"><h2 id="how">计算方法</h2>')
    s = rep(s, '<h3>常见问题</h3><dl>', '<h3 id="faq">常见问题</h3><dl>')
    rows = [[f'{y}年', f'{2026 - y} 周岁', f'{2025 - y} 周岁'] for y in (2000, 2005, 2007, 2008, 2010, 2015)]
    sec = ('<h3 id="table">按出生年份查周岁（2026年）</h3>'
           '<p>先说结论：周岁 = 今年年份 − 出生年份；如果今年的生日还没到，再减 1。比如 2007 年 8 月出生，2026 年 8 月生日过后是 <b>19 周岁</b>。</p>'
           + k.tbl(['出生年份', '2026年生日过后', '2026年生日之前'], rows) +
           '<p>想精确到几个月几天，就在上面填出生日期，计算器会直接算出来。</p>')
    s = k.ins_before(s, '<h3 id="faq">', sec)
    faq = [('2007年8月出生今年几周岁？',
            '2026年8月的生日已经过了，所以2026年是19周岁；到2027年8月生日过后满20周岁。'),
           ('怎么查自己的周岁？',
            '在上面填出生日期，计算器会显示你现在几周岁几个月几天。自己算的话：用今年年份减去出生年份，如果今年生日还没到，再减1。例如1998年10月出生，2026年12月是28周岁。')]
    s = k.dl_faq(s, faq, '<h3 id="faq">常见问题</h3>')
    s = k.ld_add(s, faq)
    s = put_top(s, top([('作者', 'Hong Life 计算器'), ('核对日期', '2026-12-06'), ('来源', '本页计算公式（周岁算法）')],
                       [('form', '填写出生日期'), ('how', '计算方法'), ('table', '按出生年份查周岁'), ('faq', '常见问题')], '本页目录'),
                '<section class="panel"')
    k.save(p, s)


if __name__ == '__main__':
    en_time(); es_jub(); zh_age()
