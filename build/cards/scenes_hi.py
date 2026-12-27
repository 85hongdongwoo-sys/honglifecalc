"""힌디어(/hi/) 카드 그림 (2026-12-27) — 다른 나라 그림에 맞는 것이 없는 계산기만. 규칙 같음: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음.
(card_images.json 에는 직접 쓰지 않고 cards_hi.json 으로 넘김)"""
from lib import *
from scenes_intl import cup

SHEET = "/home/claude/hs_work/uni/hi/cards_sheet_hi.png"
COLS = 4
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def truck():
    w = lambda x: f'<circle cx="{x}" cy="-24" r="24" fill="{C["ind"]}"/><circle cx="{x}" cy="-24" r="10" fill="{C["lav"]}"/>'  # noqa
    return (f'<rect x="-150" y="-170" width="190" height="140" rx="12" fill="{C["ind2"]}"/><path d="M-118 -170v140M-86 -170v140M-54 -170v140M-22 -170v140M10 -170v140" stroke="{C["vio2"]}" stroke-width="6"/>'
            f'<path d="M48 -30v-100h50q14 0 20 14l24 46v40z" fill="{C["vio"]}"/><path d="M68 -114h28q7 0 10 7l14 32h-52z" fill="{C["sky"]}"/>'
            + w(-100) + w(-40) + w(96))


SCENES = [
    ("/hi/nit-75-percent-eligibility-calculator.html", "hi-nit-75", u("hi-nit-75", [
        shadow(290, G, 130), p(exam_sheet(170, 220), 290, 280, 1, -6), p(grad_cap(190, C["ind2"]), 500, 230), shadow(560, G, 80), p(target(60), 610, 325)], bg=2)),
    ("/hi/goods-carriage-presumptive-income-calculator.html", "hi-goods-carriage", u("hi-goods-carriage", [
        shadow(320, G, 190), p(truck(), 320, G, 1.15), p(coin_stack(4), 610, G), p(cloud(130, C["lav2"]), 600, 130)], bg=4)),
    ("/hi/percentage-change-calculator.html", "hi-percent-change", u("hi-percent-change", [
        shadow(300, G, 130), p(chart_card(240, 180, "bars", "up"), 300, 290, 1, -4), p(pie(75), 540, 300), shadow(540, G, 60), p(arrow(110, C["vio"], -50, 18), 640, 190)], bg=1)),
    ("/hi/health/water-intake-calculator.html", "hi-water", u("hi-water", [
        shadow(290, G, 90), p(jar(200, C["sky"], .75), 290, G), p(droplet(44, C["sky"]), 480, 270), p(droplet(24, C["ind2"]), 540, 200), p(clock(56), 610, 320), shadow(610, G, 50)], bg=5)),
    ("/hi/health/sleep-calculator.html", "hi-sleep", u("hi-sleep", [
        shadow(300, G, 100), p(alarm_clock(90), 300, 290), p(moon(80, C["gold3"]), 540, 200), p(star(18, C["gold3"]), 640, 130), p(star(12, C["lav2"]), 440, 130), p(cloud(170, C["lav"]), 560, 320)], bg=7)),
    ("/hi/health/heart-rate-zone-calculator.html", "hi-heart-rate", u("hi-heart-rate", [
        shadow(290, G, 100), p(heart(110, C["coral"]), 290, 270), p(pulse_line(260, C["ind"]), 480, 200), p(stopwatch(70), 590, 310), shadow(590, G, 55)], bg=0)),
    ("/hi/health/blood-pressure-category-calculator.html", "hi-blood-pressure", u("hi-blood-pressure", [
        shadow(290, G, 110), p(clipboard(170, 220, cross=True), 290, 280, 1, -5), p(meter(80), 520, 290), shadow(520, G, 70), p(heart(36, C["coral"]), 640, 190)], bg=3)),
    ("/hi/health/period-calculator.html", "hi-period", u("hi-period", [
        shadow(300, G, 120), p(calendar(200, 190, mark=(1, 2), marks2=((1, 3), (1, 4)), band=C["coral"]), 300, 290, 1, -4), p(flower(60, C["vio2"]), 540, 300), p(droplet(26, C["coral"]), 640, 210)], bg=6)),
    ("/hi/math/triangle-calculator.html", "hi-geometry", u("hi-geometry", [
        shadow(320, G, 150), p(triangle_ruler(210), 300, 290), p(compass_tool(), 520, 290), p(pencil(170, C["vio"]), 640, 300, 1, 20)], bg=1)),
    ("/hi/math/dice-probability-calculator.html", "hi-dice", u("hi-dice", [
        shadow(290, G, 90), p(dice(140, 5), 290, 310, 1, -10), p(dice(100, 3), 460, 335, 1, 12), shadow(460, G, 60), p(coin(44), 610, 220)], bg=4)),
    ("/hi/math/average-calculator.html", "hi-statistics", u("hi-statistics", [
        shadow(280, G, 120), p(chart_card(220, 170, "bars"), 280, 290, 1, -4), p(calculator(130, 180), 500, 295, 1, 6), shadow(500, G, 60), p(pie(52), 640, 210)], bg=2)),
    ("/hi/science/ohms-law-calculator.html", "hi-ohm", u("hi-ohm", [
        shadow(280, G, 70), p(bulb(210), 280, 280), p(bolt(130, C["gold"]), 440, 270), p(plug(150), 590, 300)], bg=7)),
    ("/hi/tech/random-password-generator.html", "hi-password", u("hi-password", [
        shadow(300, G, 80), p(phone(130, 240), 300, 270, 1, -5), p(shield(180, C["ind2"]), 500, 290), shadow(500, G, 70), p(star(18, C["gold3"]), 620, 160)], bg=5)),
    ("/hi/convert/time-zone-converter.html", "hi-time-zone", u("hi-time-zone", [
        shadow(290, G, 90), p(globe(105), 290, 280), p(clock(64), 500, 220), p(clock(48, C["vio"], (30, 180)), 610, 320), shadow(560, G, 80)], bg=0)),
]
