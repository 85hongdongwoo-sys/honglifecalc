"""France (/fr/) card scenes — 2026-12-23. Same style as scenes_intl.py / scenes_de.py: no text, blue-violet palette, no brown/green.
usage: python3 render.py scenes_fr  (or the merge-safe wrapper that re-reads card_images.json right before writing)"""
from lib import *
from scenes_br import key_icon
from scenes_intl import laptop, stroller, seal, cash_register, cup, basket, apartment, rocket

SHEET = "/home/claude/redesign_shots/cards_sheet_fr.png"
COLS = 6
p = place
G = 392


def u(key, parts, **kw):
    return lambda: scene(key, parts, **kw)


def payslip(w=150, h=200, col=None):
    """bulletin de paie: sheet with two columns of lines and a highlighted total band"""
    col = col or C["paper"]
    s = [f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="12" fill="{col}"/>',
         f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h*.16:.0f}" rx="12" fill="{C["ind2"]}"/>']
    for i in range(5):
        y = -h / 2 + h * .26 + i * h * .11
        s.append(f'<rect x="{-w*.38:.0f}" y="{y:.0f}" width="{w*.42:.0f}" height="8" rx="4" fill="{C["lav2"]}"/>')
        s.append(f'<rect x="{w*.12:.0f}" y="{y:.0f}" width="{w*.26:.0f}" height="8" rx="4" fill="{C["lav"]}"/>')
    s.append(f'<rect x="{-w*.4:.0f}" y="{h/2-h*.18:.0f}" width="{w*.8:.0f}" height="{h*.1:.0f}" rx="6" fill="{C["vio2"]}"/>')
    return ''.join(s)


def eiffel(h=260):
    """simple lattice tower silhouette (no text)"""
    w = h * .42
    return (f'<path d="M{-w/2:.0f} 0L{-w*.12:.0f} {-h*.55:.0f}L-6 {-h:.0f}h12L{w*.12:.0f} {-h*.55:.0f}L{w/2:.0f} 0h{-w*.22:.0f}'
            f'a{w*.28:.0f} {w*.28:.0f} 0 0 0 {-w*.56:.0f} 0z" fill="{C["ind2"]}"/>'
            f'<rect x="{-w*.3:.0f}" y="{-h*.3:.0f}" width="{w*.6:.0f}" height="10" rx="4" fill="{C["ink2"]}"/>'
            f'<rect x="{-w*.17:.0f}" y="{-h*.58:.0f}" width="{w*.34:.0f}" height="8" rx="4" fill="{C["ink2"]}"/>')


def charger(h=190):
    return (f'<rect x="-34" y="{-h}" width="68" height="{h}" rx="14" fill="{C["ind2"]}"/>'
            f'<rect x="-22" y="{-h+20}" width="44" height="40" rx="6" fill="{C["sky"]}"/>'
            f'<path d="M-6 {-h+70}l-10 22h14l-8 22 22 -30h-14l8 -14z" fill="{C["gold"]}"/>'
            f'<path d="M34 {-h*.45:.0f}c60 0 60 {h*.4:.0f} 110 {h*.4:.0f}" fill="none" stroke="{C["ink"]}" stroke-width="9" stroke-linecap="round"/>')


def badge(r=40, col=None):
    col = col or C["vio2"]
    return f'<circle r="{r}" fill="{col}"/><circle r="{r*.7:.0f}" fill="none" stroke="{C["paper"]}" stroke-width="5"/>' + star(r * .32, C["paper"])


def medal(r=40, col=None):
    """mention: medal with ribbon"""
    col = col or C["gold"]
    return (f'<path d="M{-r*.6:.0f} {-r*2.1:.0f}l{r*.35:.0f} {r*1.3:.0f}h{r*.5:.0f}l{-r*.35:.0f} {-r*1.3:.0f}z" fill="{C["vio2"]}"/>'
            f'<path d="M{r*.6:.0f} {-r*2.1:.0f}l{-r*.35:.0f} {r*1.3:.0f}h{-r*.5:.0f}l{r*.35:.0f} {-r*1.3:.0f}z" fill="{C["ind2"]}"/>'
            + coin(r, col))


def car_card(w=170, h=110):
    """certificat d'immatriculation: card with car silhouette block + lines"""
    return (f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="12" fill="{C["paper"]}"/>'
            f'<rect x="{-w/2+12}" y="{-h/2+14}" width="{w*.34:.0f}" height="{h*.5:.0f}" rx="8" fill="{C["lav2"]}"/>'
            f'<rect x="{-w/2+20}" y="{-h/2+30}" width="{w*.24:.0f}" height="{h*.16:.0f}" rx="6" fill="{C["ind2"]}"/>'
            + ''.join(f'<rect x="{-w*.05:.0f}" y="{-h/2+18+i*20}" width="{w*.48:.0f}" height="8" rx="4" fill="{C["lav"]}"/>' for i in range(4)))


SCENES = [
    # Travail et salaire
    ("/fr/salaire-brut-net.html", "fr-salaire-brut-net", u("fr-salaire-brut-net", [
        shadow(290, G, 110), p(payslip(160, 210), 280, 270, 1, -4), p(arrow(110, C["coral"], 0, 16), 430, 270),
        p(wallet(150, 105), 580, 320), p(banknote(90, 46, C["vio2"]), 580, 230, .9, -8)], bg=0)),
    ("/fr/salaire-net-en-brut.html", "fr-salaire-net-en-brut", u("fr-salaire-net-en-brut", [
        shadow(270, G, 100), p(wallet(150, 105), 250, 320), p(arrow(110, C["ind2"], 180, 16), 420, 260),
        p(payslip(150, 200), 580, 270, 1, 5), p(coin(20), 230, 210)], bg=3)),
    ("/fr/smic-2026.html", "fr-smic", u("fr-smic", [
        shadow(320, G, 130), p(banknote(150, 76, C["lav"]), 280, 330, 1, -6), p(banknote(150, 76, C["vio2"]), 300, 290, 1, 4),
        p(arrow(130, C["coral"], -55, 18), 480, 260), p(calendar(110, 110, mark=(0, 0)), 620, 250, 1, 6), shadow(620, G, 55)], bg=5)),
    ("/fr/heures-supplementaires.html", "fr-heures-sup", u("fr-heures-sup", [
        shadow(280, G, 100), p(alarm_clock(80), 280, 300), p(moon(40, C["lav"]), 170, 140),
        p(coin_stack(3, 34, 10, 13), 460, G), p(coin_stack(5, 34, 10, 13), 540, G), p(sparkle(620, 180, 16, C["gold3"]), 0, 0)], bg=7)),
    ("/fr/conges-payes.html", "fr-conges-payes", u("fr-conges-payes", [
        shadow(260, G, 110), p(beach_chair(), 260, G, .9), p(parasol(110), 220, G), p(sun(40), 140, 120),
        p(calendar(140, 140, mark=(2, 1), marks2=((2, 2), (2, 3))), 560, 270, 1, -5), shadow(560, G, 70)], bg=2)),
    ("/fr/prime-de-noel-13e-mois.html", "fr-13e-mois", u("fr-13e-mois", [
        shadow(320, G, 140), p(xmas_tree(200), 230, G), p(envelope(150, 100), 420, 330, 1, -6), p(banknote(100, 52, C["vio2"]), 430, 270, .9, 10),
        p(calendar(110, 110, mark=(3, 3)), 610, 260, 1, 6), shadow(610, G, 55)], bg=6)),
    ("/fr/indemnite-licenciement.html", "fr-licenciement", u("fr-licenciement", [
        shadow(300, G, 120), p(box(170, C["lav2"]), 290, G), p(briefcase(110, 80, C["vio"]), 290, 270, .9, -8),
        p(doc(120, 160, 5), 490, 290, 1, 6), shadow(490, G, 55), p(coin_stack(3, 32, 10, 12), 630, G)], bg=1)),
    ("/fr/indemnite-rupture-conventionnelle.html", "fr-rupture-conventionnelle", u("fr-rupture-conventionnelle", [
        shadow(330, G, 140), p(doc(140, 180, 5, check=True), 300, 280, 1, -5), p(pen(170), 380, 300, 1, -40),
        p(seal(30), 340, 340), p(coin_stack(4, 36, 11, 14), 560, G), p(coin(24), 650, 230)], bg=4)),
    ("/fr/horaire/", "fr-taux-horaire", u("fr-taux-horaire", [
        shadow(270, G, 100), p(clock(80, hands=(-30, 90)), 270, 280), p(chart_card(170, 120, "bars"), 480, 270, 1, 5),
        p(coin(24), 620, 330), p(coin(18), 650, 270)], bg=3)),
    ("/fr/salaire/", "fr-tableaux-brut-net", u("fr-tableaux-brut-net", [
        shadow(320, G, 140), p(clipboard(160, 210), 270, 270, 1, -3), p(payslip(120, 160), 440, 290, 1, 7),
        p(banknote(110, 56, C["lav"]), 610, 320, 1, -8), p(coin(20), 640, 220)], bg=0)),
    # Impôts
    ("/fr/calcul-tva.html", "fr-tva", u("fr-tva", [
        shadow(320, G, 130), p(shop(200), 290, G), p(tag(110, 70, C["coral"]), 490, 220, 1, -14), p(receipt(90, 140), 600, 310, 1, 8),
        shadow(600, G, 45)], bg=2)),
    ("/fr/impot-revenu-2026.html", "fr-impot-revenu", u("fr-impot-revenu", [
        shadow(300, G, 120), p(laptop(220), 290, G), p(family(), 500, G, .7), p(pie(56, (.7, .3), [C["ind2"], C["lav2"]]), 620, 200)], bg=5)),
    ("/fr/frais-de-notaire.html", "fr-frais-notaire", u("fr-frais-notaire", [
        shadow(270, G, 110), p(house(170, roof=C["vio"]), 260, G), p(scroll_diploma(160), 450, 280, 1, -6),
        p(key_icon(), 600, 220, .9, 20), p(coin_stack(3, 32, 10, 12), 630, G)], bg=6)),
    ("/fr/droits-de-succession.html", "fr-succession", u("fr-succession", [
        shadow(320, G, 130), p(family(), 280, G), p(envelope(130, 86), 470, 310, 1, 6), p(scales(170, -8, 120), 600, G, .7)], bg=1)),
    ("/fr/plus-value-immobiliere.html", "fr-plus-value", u("fr-plus-value", [
        shadow(270, G, 100), p(house(160, roof=C["ind"]), 260, G), p(arrow(140, C["coral"], -50, 18), 420, 250),
        p(hourglass(130), 580, 300), p(tag(90, 58, C["sky2"]), 650, 180, 1, 12)], bg=4)),
    ("/fr/plafond-per-deduction.html", "fr-per", u("fr-per", [
        shadow(300, G, 120), p(piggy(170, C["lilac"]), 290, 330), p(shield(130, C["ind"]), 480, 290), shadow(480, G, 50),
        p(beach_chair(), 630, G, .55)], bg=7)),
    ("/fr/credit-impot-garde-enfant.html", "fr-garde-enfant", u("fr-garde-enfant", [
        shadow(300, G, 120), p(stroller(190), 280, G), p(balloon(36, C["pink"]), 430, 160), p(receipt(100, 150), 520, 290, 1, -6),
        shadow(520, G, 50), p(coin(22), 640, 320)], bg=2)),
    # Aides et retraite
    ("/fr/allocation-chomage.html", "fr-chomage", u("fr-chomage", [
        shadow(300, G, 110), p(umbrella(110, C["ind2"]), 290, 250), p(briefcase(130, 92, C["vio"]), 290, 360),
        p(calendar(110, 110, mark=(1, 0), marks2=((1, 1), (1, 2))), 500, 280, 1, 6), shadow(500, G, 55), p(coin_stack(3, 32, 10, 12), 640, G)], bg=0)),
    ("/fr/chomage/", "fr-chomage-guide", u("fr-chomage-guide", [
        shadow(300, G, 110), p(books(170), 290, G), p(lifebuoy(60), 290, 220), p(chart_card(150, 110, "line", trend="down"), 500, 270, 1, 6),
        p(coin(22), 640, 330)], bg=5)),
    ("/fr/pension-retraite.html", "fr-retraite", u("fr-retraite", [
        shadow(270, G, 100), p(beach_chair(), 260, G, .9), p(sun(40), 190, 120), p(hourglass(140), 450, 300),
        p(coin_stack(5, 34, 10, 13), 610, G)], bg=3)),
    ("/fr/allocations-familiales.html", "fr-allocations-familiales", u("fr-allocations-familiales", [
        shadow(330, G, 150), p(family(), 290, G), p(house(120, roof=C["coral2"]), 470, G), p(heart(30, C["pink"]), 470, 190),
        p(envelope(110, 72), 630, 320, 1, 8)], bg=6)),
    ("/fr/benefits/", "fr-aides", u("fr-aides", [
        shadow(350, G, 160), p(shield(150, C["vio"]), 280, 300), p(gift(100, C["ind2"], C["gold"]), 440, G - 10),
        p(lifebuoy(56), 590, 250), p(coin(22), 640, 340)], bg=1)),
    ("/fr/ce-qui-change-2027.html", "fr-ce-qui-change", u("fr-ce-qui-change", [
        shadow(320, G, 130), p(calendar(150, 150, mark=(0, 0), band=C["vio"]), 270, 280, 1, -5), p(rocket(170), 450, 300, .9, 20),
        p(badge(34), 600, 230), p(sparkle(660, 140, 16, C["gold3"]), 0, 0)], bg=4)),
    # Immobilier, épargne, crédit, micro-entreprise
    ("/fr/capacite-d-emprunt.html", "fr-capacite-emprunt", u("fr-capacite-emprunt", [
        shadow(360, G, 170), p(house(190, roof=C["ind"]), 280, G), p(scales(200, 6, 140), 520, G, .8), p(coin(24), 650, 230)], bg=7)),
    ("/fr/pret-immobilier.html", "fr-pret-immobilier", u("fr-pret-immobilier", [
        shadow(320, G, 150), p(apartment(150, 230), 260, G), p(stairs(5, 200, 130, down=True), 470, G),
        p(calendar(90, 90, mark=(3, 2)), 640, 210, 1, 8)], bg=0)),
    ("/fr/livret-a-interets.html", "fr-livret-a", u("fr-livret-a", [
        shadow(300, G, 120), p(books(120), 230, G), p(piggy(170, C["lav2"]), 400, 330), p(coin(26), 560, 220),
        p(coin(20), 610, 290), p(coin(16), 650, 200)], bg=2)),
    ("/fr/calcul-objectif-epargne.html", "fr-objectif-epargne", u("fr-objectif-epargne", [
        shadow(300, G, 110), p(target(90), 300, 270), p(dart(120), 360, 240, 1, -30), p(jar(150, C["gold3"], .55), 540, G),
        p(sparkle(640, 150, 14, C["gold3"]), 0, 0)], bg=3)),
    ("/fr/calcul-interets-composes.html", "fr-interets-composes", u("fr-interets-composes", [
        shadow(360, G, 160), p(snowball_curve(300, 180), 330, 330), p(coin_tree(200), 600, G, .8)], bg=6)),
    ("/fr/loan-calculator.html", "fr-simulateur-pret", u("fr-simulateur-pret", [
        shadow(300, G, 110), p(calculator(130, 180), 280, 310, 1, -5), p(credit_card(150, 96), 470, 280, 1, 10),
        p(calendar(100, 100, mark=(1, 1), marks2=((1, 2), (1, 3))), 620, 270, 1, -6), shadow(620, G, 50)], bg=1)),
    ("/fr/cotisations-micro-entrepreneur.html", "fr-micro-entrepreneur", u("fr-micro-entrepreneur", [
        shadow(300, G, 120), p(laptop(200), 280, G), p(cup(80), 420, G), p(pie(62, (.22, .78), [C["coral"], C["lav2"]]), 560, 240),
        p(coin_stack(3, 30, 9, 12), 640, G)], bg=5)),
    # Auto et carburant
    ("/fr/bareme-kilometrique-2026.html", "fr-bareme-kilometrique", u("fr-bareme-kilometrique", [
        p(road(640), 400, 380), p(car(190, C["ind2"]), 280, 365), p(pin(70, C["coral"]), 580, 200), p(receipt(80, 120), 620, 320, 1, 6),
        p(map_card(120, 80), 170, 180, .9, -8)], bg=4, ground=False)),
    ("/fr/bareme-kilometrique/voiture-electrique.html", "fr-bareme-electrique", u("fr-bareme-electrique", [
        shadow(300, G, 140), p(car(220, C["sky2"]), 300, 365), p(bolt(90, C["gold"]), 300, 190), p(arrow(110, C["vio"], -45, 16), 500, 250),
        p(coin(24), 620, 300)], bg=7)),
    ("/fr/taxe-regionale-carte-grise.html", "fr-carte-grise", u("fr-carte-grise", [
        shadow(320, G, 150), p(car(230, C["vio2"]), 300, 365), p(car_card(170, 110), 530, 240, 1, 6), p(map_card(110, 76), 640, 340, .9, -6)], bg=2)),
    ("/fr/calcul-cout-carburant.html", "fr-cout-carburant", u("fr-cout-carburant", [
        shadow(250, G, 90), p(fuel_pump(200), 250, G), p(droplet(28, C["sky2"]), 370, 200), p(wallet(130, 90), 520, 330),
        p(coin(22), 640, 240)], bg=0)),
    ("/fr/carburant-moins-cher-autour-de-moi.html", "fr-carburant-moins-cher", u("fr-carburant-moins-cher", [
        shadow(330, G, 140), p(map_card(240, 160), 330, 270, 1, -3), p(pin(80, C["coral"]), 290, 250), p(pin(60, C["vio2"]), 400, 230),
        p(fuel_pump(150), 600, G, .8)], bg=3)),
    ("/fr/carte-bornes-recharge.html", "fr-bornes-recharge", u("fr-bornes-recharge", [
        shadow(270, G, 80), p(charger(200), 250, G), p(car(190, C["lav"]), 470, 365), p(phone(80, 140), 650, 260, .9, 8)], bg=6)),
    # Vie quotidienne
    ("/fr/calcul-consommation-electrique.html", "fr-conso-electrique", u("fr-conso-electrique", [
        shadow(300, G, 110), p(tv(200), 290, 330), p(bulb(120), 470, 280), p(meter(56), 610, 270), p(plug(80), 620, 360, 1, 20)], bg=1)),
    ("/fr/calcul-nombre-de-jours.html", "fr-nombre-de-jours", u("fr-nombre-de-jours", [
        shadow(400, G, 200), p(calendar(130, 130, mark=(1, 0)), 230, 290, 1, -6), p(hourglass(120), 400, 300),
        p(calendar(130, 130, mark=(2, 3), band=C["vio"]), 570, 290, 1, 6)], bg=5)),
    # Examens et bac
    ("/fr/note-necessaire-mention-bac.html", "fr-mention-bac", u("fr-mention-bac", [
        shadow(300, G, 110), p(medal(46), 280, 300), p(ladder(200), 440, G, .8), p(grad_cap(140), 600, 220, 1, 10)], bg=4)),
    ("/fr/simulateur-rattrapage-bac.html", "fr-rattrapage-bac", u("fr-rattrapage-bac", [
        shadow(300, G, 110), p(lifebuoy(70), 260, 260), p(exam_sheet(140, 180), 430, 290, 1, 5), shadow(430, G, 60),
        p(mic(140), 600, G, .8)], bg=7)),
    ("/fr/calcul-moyenne-bac.html", "fr-moyenne-bac", u("fr-moyenne-bac", [
        shadow(300, G, 110), p(scroll_diploma(200), 290, 290, 1, -6), p(scales(170, -6, 120), 500, G, .8), p(star(18, C["gold"]), 640, 150)], bg=0)),
    ("/fr/calcul-moyenne-bac-technologique.html", "fr-moyenne-bac-techno", u("fr-moyenne-bac-techno", [
        shadow(300, G, 110), p(atom(60), 250, 240), p(flask(140, C["sky"]), 380, G), p(lined_paper(150, 190), 540, 280, 1, 6),
        shadow(540, G, 60)], bg=2)),
    ("/fr/calcul-moyenne-licence-ects.html", "fr-licence-ects", u("fr-licence-ects", [
        shadow(320, G, 130), p(books(180), 280, G), p(grad_cap(150), 280, 230, 1, -8), p(chart_card(150, 110, "bars"), 510, 270, 1, 6),
        p(badge(26, C["ind2"]), 640, 330)], bg=6)),
    # Famille
    ("/fr/pregnancy-due-date-calculator.html", "fr-date-accouchement", u("fr-date-accouchement", [
        shadow(300, G, 110), p(stroller(180), 280, G), p(heart(36, C["pink"]), 270, 160), p(calendar(130, 130, mark=(3, 1)), 500, 280, 1, 5),
        shadow(500, G, 60), p(flower(26, C["lilac"]), 640, 220)], bg=3)),
]
