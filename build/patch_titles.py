#!/usr/bin/env python3
"""Rewrite search snippets (title + meta description + og/twitter) of pages that already sit on
page 1 of Google (avg position 6-13) but get no clicks. Rule (2026-12-10, user): short title (<=60 chars) with the
search phrase first and a reason to click; don't give the whole answer away; description (<=160) says what the
reader can work out for themselves on the page. Numbers only from the page itself; never invent figures.
2026-12-12 (user): lead with the phrase people actually type (how much, how long, test, after tax) instead of "Calculator"; keep "Calculator" only where it is itself the main search (slope, time, MELD, cell doubling).
Run at deploy before patch_hreflang.py:  python3 build/patch_titles.py _site"""
import html, pathlib, re, sys

SITE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "_site")

T = {
    'en/home/tv-series-duration-calculator.html': (
        'How Long to Binge a Whole Show? Finish Date',
        "Enter episodes and runtime to see total watch time and the date you'll finish. Skip intros, watch at 1.25x-2x and set your hours per day."),
    'en/science/cell-doubling-time-calculator.html': (
        'Cell Doubling Time Calculator with Growth Rate',
        'Enter start and end cell counts and the time between them to get doubling time and growth rate per hour, with the formula and a worked example.'),
    'en/money/balance-transfer-calculator.html': (
        'Is a 0% Balance Transfer Worth It? Savings by Month',
        'See how much a 0% intro APR card saves after the transfer fee, month by month. Enter your balance, APR and monthly payment to compare.'),
    'en/home/reading-challenge-calculator.html': (
        'Pages a Day to Hit Your Reading Goal',
        "Enter your yearly book goal and how far you've got to see the pages a day you need and whether you're on track to finish by Dec 31."),
    'en/math/slope-calculator.html': (
        'Slope Calculator with Steps and Graph',
        'Enter two points to get the slope, y = mx + b, angle and grade % with every step shown and a graph, so you can check your own work.'),
    'en/travel-budget-calculator.html': (
        'How Much Will My Trip Cost? Budget by City',
        'Pick a city and travel style to pre-fill flights, hotel, food and transport, then change any line to see your own total trip budget.'),
    'es/calculadora-jubilacion.html': (
        '¿Cuánto Cobraré de Jubilación? Cálculo 2026-2027',
        'Pon tus años cotizados y tu base y mira tu pensión al momento: del 50 % con 15 años al 100 % con 36,5-37 años. Tope 2026: 3.359,60 €.'),
    'en/health/meld-score-calculator.html': (
        'MELD-Na Score Calculator with Formula Steps',
        'Enter bilirubin, INR, creatinine and sodium to get MELD and MELD-Na, with the dialysis rule and each step of the formula shown. Not medical advice.'),
    'en/home/reading-speed-calculator.html': (
        'Reading Speed Test: What Is Your WPM?',
        'Time yourself on a passage to get your words per minute, see how you compare with the adult average, and how long your book will take.'),
    'us/bonus-tax-calculator.html': (
        'Bonus After Tax 2026: What You Take Home',
        'Bonuses are withheld at 22% federal plus 7.65% FICA and state tax. Enter your bonus and state tax rate to see what lands in your account.'),
    'en/home/drive-time-calculator.html': (
        'How Long Is the Drive? Drive Time and Arrival',
        "Enter distance, average speed and departure time to see your total driving time and when you'll arrive, with breaks included."),
    'en/home/time-calculator.html': (
        'Time Calculator: Add or Subtract Hours and Minutes',
        'Add or subtract hours, minutes and seconds, or find the time 30 minutes after 5:48. Shows the answer in decimal hours too.'),
}


def esc(x):
    return html.escape(x, quote=True)


def patch(p, title, desc):
    s = p.read_text(encoding="utf-8")
    o = s
    full = title if "Hong Life" in title else title
    s = re.sub(r"<title>.*?</title>", lambda m: f"<title>{esc(full)}</title>", s, count=1, flags=re.S)
    for pat, val in ((r'(<meta name="description" content=")[^"]*', desc),
                     (r'(<meta property="og:title" content=")[^"]*', title),
                     (r'(<meta property="og:description" content=")[^"]*', desc),
                     (r'(<meta name="twitter:title" content=")[^"]*', title),
                     (r'(<meta name="twitter:description" content=")[^"]*', desc)):
        s = re.sub(pat, lambda m: m.group(1) + esc(val), s, count=1)
    if s != o:
        p.write_text(s, encoding="utf-8")
        return True
    return False


n = 0
for rel, (t, d) in T.items():
    p = SITE / rel
    if p.exists() and patch(p, t, d):
        n += 1
print("titles patched:", n, "/", len(T))
