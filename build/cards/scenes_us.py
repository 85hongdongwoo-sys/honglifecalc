"""미국(/us/) 계산기 카드 그림 (2026-12-23) — scenes_intl.py 와 같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다르게.
python3 build/cards/render.py scenes_us"""
from lib import *
from scenes_br import key_icon
from scenes_intl import laptop, seal, cash_register, cup, basket, apartment, rocket, pill, stroller, u

SHEET = "/home/claude/redesign_shots/cards_sheet_us.png"
p = place
G = 392


def bracket_steps():  # tax brackets: rising stairs of bars
    return stairs(5, 300, 170, C["ind2"], down=False)


SCENES = [
    ("/us/2027-tax-brackets.html", "us-tax-brackets-2027", u("us-tax-brackets-2027", [
        shadow(330, G, 160), p(bracket_steps(), 330, G), p(coin(26), 230, 250), p(coin(26), 330, 205), p(coin(26), 430, 160),
        p(calendar(110, 110, mark=(0, 0), band=C["vio"]), 610, 260, 1, 8), shadow(610, G, 55)], bg=2)),
    ("/us/bonus-tax-calculator.html", "us-bonus-tax", u("us-bonus-tax", [
        shadow(300, G, 100), p(gift(170, C["vio2"], C["gold"]), 300, G - 10), p(receipt(100, 150), 470, 290, 1, -8),
        p(banknote(130, 66, C["ind2"]), 590, 220, 1, 14), p(coin(22), 620, 330), p(star(18, C["gold3"]), 200, 150)], bg=4)),
    ("/us/pmi-calculator.html", "us-pmi", u("us-pmi", [
        shadow(300, G, 130), p(house(220, roof=C["vio"]), 300, G), p(umbrella(120, C["ind2"]), 300, 170, .9),
        p(doc(120, 160, accent=C["sky"]), 540, 330, 1, 6), shadow(540, G, 60), p(coin(22), 640, 250)], bg=1)),
    ("/us/fire-calculator.html", "us-fire", u("us-fire", [
        shadow(260, G, 90), p(rocket(220), 260, 280, 1, 20), p(snowball_curve(260, 160), 520, 300),
        p(beach_chair(), 650, G, .7), p(sun(40), 650, 110)], bg=7)),
    ("/us/hourly/", "us-hourly-table", u("us-hourly-table", [
        shadow(250, G, 80), p(time_clock(170), 250, G), p(punch_card(100, 140), 400, 300, 1, -10),
        p(coin_stack(3), 540, G), p(coin_stack(5), 620, G), p(coin_stack(7), 700, G)], bg=0)),
    ("/us/live/", "us-salary-where-you-live", u("us-salary-where-you-live", [
        shadow(400, G, 200), p(building(90, 200, C["ind2"], seed=3), 230, G), p(building(110, 250, C["vio2"], seed=5), 330, G),
        p(house(140, roof=C["ind"]), 470, G), p(pin(110, C["coral"]), 470, 210), p(wallet(130, 90), 640, 340, 1, -6)], bg=3)),
    ("/us/2027-paycheck-calculator.html", "us-paycheck-2027", u("us-paycheck-2027", [
        shadow(290, G, 110), p(laptop(220), 290, G), p(envelope(130, 86, C["lav2"]), 500, 300, 1, 8),
        p(calendar(120, 120, mark=(1, 0), band=C["coral"]), 640, 240, 1, -6), shadow(640, G, 50)], bg=5)),
    ("/us/salary/", "us-salary-after-tax", u("us-salary-after-tax", [
        shadow(330, G, 150), p(banknote(170, 86, C["vio2"]), 280, 300, 1, -8), p(scissors(1.1), 400, 250, 1, 20),
        p(banknote(120, 60, C["ind2"]), 520, 320, 1, 6), p(pie(70, (.7, .3), (C["ind"], C["coral"])), 640, 210)], bg=6)),
    ("/us/senior-deduction-calculator.html", "us-senior-deduction", u("us-senior-deduction", [
        shadow(300, G, 110), p(cup(120), 230, G), p(receipt(110, 170), 360, 300, 1, -6), p(shield(150, C["vio"]), 530, 270), shadow(530, G, 60),
        p(coin(24), 650, 320)], bg=2)),
    ("/us/tax-refund/", "us-tax-refund", u("us-tax-refund", [
        shadow(320, G, 120), p(envelope(200, 130, C["paper"], open_=True), 320, 330), p(banknote(140, 70, C["ind2"]), 320, 230, 1, -6),
        p(arrow(130, C["vio"], -120, 16), 520, 200), p(calendar(110, 110, mark=(3, 1)), 610, 300, 1, 6), shadow(610, G, 55)], bg=4)),
    ("/us/quarterly-estimated-tax-calculator.html", "us-quarterly-tax", u("us-quarterly-tax", [
        shadow(300, G, 120), p(calendar(200, 180, mark=(0, 0), marks2=((1, 1), (2, 2), (3, 3)), band=C["ind"]), 300, 290), shadow(520, G, 70),
        p(pie(80, (.25, .25, .25, .25), (C["ind"], C["vio2"], C["lav"], C["coral"])), 520, 270), p(coin(22), 650, 330)], bg=0)),
    ("/us/dividend-tax-calculator.html", "us-dividend-tax", u("us-dividend-tax", [
        shadow(300, G, 100), p(coin_tree(240), 300, G), p(receipt(100, 150), 500, 290, 1, 8), p(coin(24), 600, 340), p(coin(18), 640, 300)], bg=5)),
    ("/us/child-tax-credit-calculator.html", "us-child-tax-credit", u("us-child-tax-credit", [
        shadow(330, G, 150), p(family(), 300, G, .9), p(heart(36, C["coral"]), 300, 150), p(doc(110, 150, check=True), 560, 330, 1, 8), shadow(560, G, 50)], bg=6)),
    ("/us/estate-tax-calculator.html", "us-estate-tax", u("us-estate-tax", [
        shadow(320, G, 140), p(bank(220), 320, G), p(scroll_diploma(170), 560, 260, 1, -8), p(seal(30), 610, 320), p(coin_stack(4), 180, G)], bg=1)),
    ("/us/benefits/", "us-benefits", u("us-benefits", [
        shadow(400, G, 190), p(basket(170), 250, G), p(heart(40, C["pink"]), 400, 230), p(house(150, roof=C["ind"]), 540, G),
        p(lifebuoy(50), 660, 200)], bg=3)),
    ("/us/benefits/snap-food-stamps.html", "us-snap", u("us-snap", [
        shadow(300, G, 120), p(cart(220), 300, G), p(credit_card(130, 84, C["vio2"]), 520, 260, 1, -12), p(coin(22), 600, 340)], bg=7)),
    ("/us/benefits/medicaid-eligibility.html", "us-medicaid", u("us-medicaid", [
        shadow(300, G, 100), p(stethoscope(), 290, 300), p(clipboard(150, 200, cross=True), 480, 300, 1, 6), shadow(480, G, 70), p(shield(110, C["ind2"]), 640, 260)], bg=2)),
    ("/us/social-security-calculator.html", "us-social-security", u("us-social-security", [
        shadow(300, G, 110), p(hourglass(170, C["vio"]), 230, 300), p(calendar(150, 150, mark=(2, 2), band=C["ind2"]), 400, 290, 1, -4),
        p(envelope(130, 84, C["lav2"]), 580, 330, 1, 6), p(coin(24), 600, 220)], bg=0)),
    ("/us/social-security-earnings-test-calculator.html", "us-ss-earnings-test", u("us-ss-earnings-test", [
        shadow(330, G, 140), p(scales(230, -10, 150), 330, G), p(briefcase(110, 80), 255, 250, .8), p(coin_stack(3, 30, 10, 12), 410, 230),
        p(clock(44), 620, 220)], bg=4)),
    ("/us/home-affordability-calculator.html", "us-home-affordability", u("us-home-affordability", [
        shadow(320, G, 140), p(house(200, roof=C["vio2"]), 320, G), p(magnifier(60), 470, 220, 1, -20), p(wallet(130, 90), 610, 340, 1, 6),
        p(heart(26, C["coral"]), 320, 140)], bg=6)),
    ("/us/mortgage/", "us-mortgage-table", u("us-mortgage-table", [
        shadow(300, G, 130), p(apartment(150, 230), 250, G), p(chart_card(200, 150, "bars", "down"), 460, 280, 1, 4), shadow(460, G, 80),
        p(key_icon(), 640, 210, .9, 30)], bg=5)),
    ("/us/mortgage-refinance-calculator.html", "us-refinance", u("us-refinance", [
        shadow(330, G, 140), p(house(200, roof=C["ind"]), 330, G),
        f'<path d="M520 170a90 90 0 1 1 -20 140" fill="none" stroke="{C["coral"]}" stroke-width="12" stroke-linecap="round"/>',
        p(arrow(50, C["coral"], 110, 14), 505, 315), p(coin(26), 580, 240)], bg=1)),
    ("/us/rent/", "us-rent", u("us-rent", [
        shadow(320, G, 120), p(apartment(160, 250), 320, G), p(key_icon(), 480, 200, 1, -20), p(calendar(110, 110, mark=(0, 1)), 600, 300, 1, 8), shadow(600, G, 55)], bg=3)),
    ("/us/home-sale-exclusion-calculator.html", "us-home-sale", u("us-home-sale", [
        shadow(300, G, 120), p(house(200, roof=C["vio"]), 300, G), p(tag(130, 80, C["coral"]), 450, 210, 1, 18),
        p(shield(130, C["ind2"]), 610, 280), shadow(610, G, 50)], bg=7)),
    ("/us/hsa-calculator.html", "us-hsa", u("us-hsa", [
        shadow(280, G, 90), p(piggy(190, C["vio2"]), 280, 330), p(heart(30, C["coral"]), 280, 230), p(pill(110), 470, 300, 1, -30),
        p(jar(150, C["sky"], .5), 610, G)], bg=0)),
    ("/us/529-plan-calculator.html", "us-529", u("us-529", [
        shadow(300, G, 110), p(jar(190, C["gold"], .6), 260, G), p(grad_cap(150), 260, 170, .8, -6), p(books(150), 470, G),
        p(arrow(110, C["vio"], -40, 14), 620, 230)], bg=2)),
    ("/us/emergency-fund-calculator.html", "us-emergency-fund", u("us-emergency-fund", [
        shadow(320, G, 150), p(umbrella(130, C["vio2"]), 320, 220), p(piggy(170, C["ind2"]), 320, 335), p(cloud(140, C["lav"]), 560, 140),
        p(droplet(16, C["sky"]), 540, 220), p(droplet(14, C["sky"]), 600, 250)], bg=6)),
    ("/us/roth-ira-calculator.html", "us-roth-ira", u("us-roth-ira", [
        shadow(320, G, 150), p(coin_tree(220), 270, G), p(chart_card(200, 140, "line"), 500, 260, 1, 4), p(beach_chair(), 650, G, .65)], bg=4)),
    ("/us/student-loan-calculator.html", "us-student-loan", u("us-student-loan", [
        shadow(300, G, 120), p(grad_cap(190), 300, 280, 1, -8), p(chain(3, C["lav"]), 480, 300), p(credit_card(130, 84), 620, 260, 1, 10)], bg=1)),
    ("/us/debt-to-income-calculator.html", "us-debt-to-income", u("us-debt-to-income", [
        shadow(330, G, 140), p(scales(240, 10, 150), 330, G), p(credit_card(100, 64, C["coral"]), 255, 255, .9), p(wallet(100, 70), 410, 250, .9),
        p(pie(60, (.36, .64), (C["vio"], C["lav2"])), 620, 260)], bg=7)),
    ("/us/rmd-calculator.html", "us-rmd", u("us-rmd", [
        shadow(300, G, 110), p(jar(200, C["lav"], .8), 270, G), p(arrow(110, C["coral"], 90, 16), 270, 170),
        p(calendar(130, 130, mark=(3, 4), band=C["vio"]), 480, 300, 1, -6), p(hourglass(120), 630, 300)], bg=5)),
    ("/us/self-employment-tax-calculator.html", "us-self-employment-tax", u("us-self-employment-tax", [
        shadow(300, G, 130), p(laptop(210), 300, G), p(cup(80), 460, G), p(receipt(100, 150), 580, 290, 1, 8), p(coin(22), 660, 200)], bg=3)),
    ("/us/mileage-reimbursement-calculator.html", "us-mileage", u("us-mileage", [
        p(road(700), 400, G - 6), shadow(330, G, 130), p(car(230, C["ind2"]), 330, G - 20), p(pin(100, C["coral"]), 560, 250),
        p(receipt(90, 130), 660, 260, 1, 10)], bg=0, ground=False)),
    ("/us/trump-account-calculator.html", "us-trump-account", u("us-trump-account", [
        shadow(300, G, 110), p(stroller(190), 300, G), p(piggy(130, C["vio2"]), 480, 345), p(snowball_curve(180, 110), 630, 260)], bg=2)),
]
