from lib import *

SHEET = "/home/claude/redesign_shots/cards_sheet_br.png"
p = place
G = 392  # ground line


def s13():  # 13th salary: calendar + coins + envelope + gift ribbon
    return scene("br-13-salario", [
        shadow(300, G, 110), p(calendar(190, 190, mark=(3, 3), marks2=((3, 2),)), 300, 270, 1, -6),
        shadow(500, G, 80), p(envelope(160, 104, open_=True), 500, 330, 1, 4),
        p(banknote(120, 64), 498, 262, .9, -12),
        p(coin_stack(4), 640, G), p(coin(30), 600, 140), sparkle(660, 110, 14, C["gold"])], bg=0)


def ssal():  # salario liquido: receipt (payslip) + wallet + banknotes falling
    return scene("br-salario-liquido", [
        shadow(320, G, 90), p(receipt(150, 220), 320, 270, 1, -5),
        shadow(500, G, 100), p(wallet(180, 124), 500, 330),
        p(banknote(110, 58, C["lav"]), 560, 160, .9, 18), p(coin(26), 455, 150), p(arrow(110, C["ind2"], 90, 14), 420, 210, .8)], bg=1)


def sfer():  # ferias: parasol + suitcase + sun
    return scene("br-ferias", [
        p(sun(46), 630, 110), shadow(310, G, 120), p(parasol(140), 300, 260),
        shadow(480, G, 80), p(suitcase(120, 150), 480, 310), p(coin_stack(2, 36, 11, 14), 600, G),
        p(calendar(90, 90, mark=(0, 1)), 175, 330, .9, -10)], bg=3)


def shora():  # hora extra: big alarm clock + coin plus
    return scene("br-hora-extra", [
        shadow(380, G, 110), p(alarm_clock(100), 380, 255),
        p(coin(34), 560, 190), p(coin(28), 600, 280), p(coin_stack(3, 40, 12, 15), 580, G),
        f'<path d="M545 105h46M568 82v46" stroke="{C["coral2"]}" stroke-width="14" stroke-linecap="round"/>',
        p(briefcase(110, 80), 210, 345, .9)], bg=0)


def sresc():  # rescisao: box with items + document + door-ish
    return scene("br-rescisao", [
        shadow(360, G, 130), p(box(220), 360, G - 4),
        p(doc(110, 140, 4), 330, 210, .9, -12), p(banknote(110, 56), 420, 220, .8, 14),
        shadow(570, G, 70), p(calculator(110, 150), 570, 315), p(pencil(150), 210, 350, .8, -20)], bg=2)


def sseg():  # seguro desemprego: umbrella over briefcase + coins
    return scene("br-seguro-desemprego", [
        p(umbrella(150, C["ind2"]), 390, 190), shadow(390, G, 120),
        p(briefcase(150, 104, C["vio"]), 370, 330), p(coin_stack(3, 38, 12, 15), 540, G),
        p(droplet(10), 170, 120), p(droplet(9), 230, 170), p(droplet(10), 620, 110), p(droplet(9), 660, 190)], bg=3)


def snot():  # adicional noturno: night skyline + moon + coins
    night = ('<defs><linearGradient id="nt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#312e81"/><stop offset="1" stop-color="#6366f1"/></linearGradient></defs>'
             '<rect width="800" height="450" fill="url(#nt)"/>')
    return scene("br-adicional-noturno", [
        p(moon(56), 600, 110), p(star(12, C["gold3"]), 200, 80), p(star(9, C["lav"]), 300, 130), p(star(8, C["gold3"]), 470, 70), p(star(10, C["lav"]), 700, 200),
        p(building(110, 230, C["ind"], seed=3), 250, 420), p(building(90, 290, C["ind2"], seed=5), 360, 420), p(building(120, 200, C["vio"], seed=7), 470, 420),
        f'<rect x="100" y="415" width="600" height="60" rx="10" fill="{C["ink"]}"/>',
        p(coin_stack(3, 40, 12, 15), 620, 415), p(coin(26), 640, 325)], bg=7, ground=False, zoom=1.0, under=[night])


def sins():  # insalubridade: flask + droplets + shield
    return scene("br-insalubridade", [
        shadow(330, G, 90), p(flask(220, C["vio2"]), 330, 280),
        p(shield(170, C["ind"]), 510, 260), shadow(510, G, 70),
        p(droplet(16, C["sky"]), 210, 180), p(droplet(12, C["lav"]), 180, 250), p(coin(28), 630, 330)], bg=5)


def sper():  # periculosidade: hard hat + warning + bolt
    return scene("br-periculosidade", [
        shadow(300, G, 110), p(warning(200), 300, 290),
        shadow(500, G, 100), p(hard_hat(200), 500, 360), p(bolt(110, C["gold"]), 620, 170, 1, 12),
        p(coin(24), 180, 180)], bg=6)


def shtrab():  # horas trabalhadas: time clock + punch card
    return scene("br-horas-trabalhadas", [
        shadow(340, G, 90), p(time_clock(170), 340, G),
        p(punch_card(120, 170), 520, 290, 1, 10), shadow(520, G, 70),
        p(calendar(80, 80, mark=(1, 2)), 190, 180, .9, -8)], bg=4)


def sdas():  # DAS MEI: small shop + receipt + coins
    return scene("br-das-mei", [
        shadow(340, G, 140), p(shop(230), 340, G),
        p(receipt(110, 160), 540, 280, 1, 8), shadow(540, G, 60), p(coin_stack(3, 34, 10, 13), 650, G), p(coin(22), 640, 260)], bg=1)


def sdiv():  # IR dividendos: coin tree + receipt
    return scene("br-imposto-dividendos", [
        shadow(360, G, 100), p(coin_tree(280), 360, G),
        p(receipt(110, 160), 560, 290, 1, 10), shadow(560, G, 60), p(coin(26), 200, 340)], bg=2)


def sirpfm():  # altas rendas: tall coin stacks + crown + receipt
    return scene("br-imposto-minimo-altas-rendas", [
        shadow(380, G, 140), p(coin_stack(9, 50, 15, 18), 330, G), p(coin_stack(6, 46, 14, 18), 440, G), p(coin_stack(3, 42, 13, 18), 530, G),
        p(crown(110), 330, 205), p(receipt(100, 150), 200, 300, 1, -10), p(magnifier(36), 620, 200)], bg=5)


def sinfl():  # inflacao: cart + balloon arrow up
    return scene("br-inflacao", [
        shadow(330, G, 120), p(cart(220), 330, 370),
        p(balloon(48, C["coral"]), 520, 150), p(balloon(38, C["sky"]), 590, 190), p(arrow(120, C["vio"], -60, 16), 620, 300, .9),
        p(tag(100, 64), 180, 200, .8, -18)], bg=0)


def sjc():  # juros compostos: snowball curve of growing coins + hourglass
    return scene("br-juros-compostos", [
        
        f'<path d="M170 380Q470 380 620 140" fill="none" stroke="{C["vio"]}" stroke-width="14" stroke-linecap="round" stroke-dasharray="2 26"/>',
        p(coin(18), 200, 362), p(coin(24), 320, 350), p(coin(32), 440, 318), p(coin(42), 540, 252), p(coin(54), 620, 150),
        p(hourglass(120), 210, 250, 1, -8), sparkle(700, 90, 16, C["gold"]), sparkle(560, 120, 10, C["white"])], bg=4)


def sjc2():  # juros compostos aportes: bars with coin drop + calendar
    return scene("br-juros-compostos-aportes", [
        shadow(370, G, 150), p(stairs(5, 300, 200, down=False), 370, G),
        p(coin(26), 290, 110), p(coin(26), 350, 70), p(coin(26), 410, 110), p(arrow(80, C["coral"], 90, 12), 350, 150, .7),
        p(calendar(100, 100, mark=(0, 0), marks2=((1, 0), (2, 0))), 600, 300, 1, 6)], bg=1)


def scdb():  # CDB x poupanca: piggy + bank building
    return scene("br-cdb-poupanca", [
        shadow(270, G, 120), p(bank(210), 270, G),
        shadow(510, G, 100), p(piggy(180), 510, 300), p(coin(26), 530, 175), p(coin(20), 640, 150), sparkle(660, 110, 12, C["gold"])], bg=3)


def smeta():  # meta de economia: piggy + target + dart
    return scene("br-meta-de-economia", [
        p(target(100), 520, 210), p(dart(130), 520, 210),
        shadow(300, G, 100), p(piggy(190), 300, 300), p(coin(22), 180, 160), p(coin(18), 220, 120)], bg=6)


def sres():  # reserva de emergencia: jar of coins + lifebuoy
    return scene("br-reserva-de-emergencia", [
        shadow(320, G, 80), p(jar(200, C["gold"], .62), 320, G),
        p(coin(18), 300, 260), p(coin(18), 330, 300), p(coin(18), 280, 330),
        shadow(510, G, 90), p(lifebuoy(95), 510, 290)], bg=2)


def sapos():  # aposentadoria: beach chair + sun + hourglass + coins
    return scene("br-aposentadoria", [
        p(sun(40), 170, 110), shadow(320, G, 110), p(beach_chair(), 330, G, 1.35),
        shadow(500, G, 60), p(hourglass(170), 500, 300), p(coin_stack(5, 40, 12, 16), 630, G)], bg=3)


def sviag():  # orcamento viagem: map + plane + wallet
    return scene("br-orcamento-viagem", [
        p(map_card(300, 200), 360, 270, 1, -4), p(pin(90), 450, 240), p(plane(), 560, 120, .7, -14),
        shadow(600, G, 70), p(wallet(130, 90), 610, 340), p(cloud(120), 200, 110)], bg=5)


def scomb():  # combustivel: road + car + pump
    return scene("br-gasto-combustivel", [
        p(road(760), 400, 400), p(car(240, C["ind2"]), 320, 340),
        p(fuel_pump(210), 580, 370), p(droplet(18, C["sky"]), 470, 160), p(cloud(140), 180, 110)], bg=0, ground=False)


def senerg():  # consumo energia: bulb + plug + meter
    return scene("br-consumo-energia", [
        shadow(330, G, 70), p(bulb(230), 330, 280),
        p(meter(90), 530, 300), shadow(530, G, 90), p(plug(), 560, 200, .7, 30)], bg=4)


def senerg2():  # consumo energia por aparelho: tv + washing machine + bolt
    return scene("br-consumo-energia-aparelho", [
        shadow(300, G, 130), p(tv(230), 300, 360),
        shadow(520, G, 80), p(washing_machine(140), 520, G), p(bolt(90, C["gold"]), 650, 170, 1, 10), p(bolt(60, C["gold3"]), 160, 150, 1, -10)], bg=2)


def sdesc():  # desconto: tag + shopping bag + scissors
    bag = (f'<path d="M-40 -110a40 40 0 0 1 80 0" fill="none" stroke="{C["ink"]}" stroke-width="10"/>'
           f'<path d="M-80 -110h160l12 130h-184z" fill="{C["vio2"]}"/><path d="M-80 -110h160l3 30h-166z" fill="{C["vio"]}"/>')
    return scene("br-desconto", [
        shadow(320, G, 100), p(bag, 320, G - 20),
        p(tag(170, 104, C["coral"]), 500, 200, 1, -14), p(scissors(), 560, 330, .7, 20), p(coin(22), 180, 200)], bg=6)


def sdiv2():  # quitar dividas: credit card cut + broken chain
    return scene("br-quitar-dividas", [
        p(credit_card(200, 126), 330, 230, 1, -12), p(scissors(), 470, 260, .9, 160),
        p(chain(3), 210, 360, .9, 0), p(chain(2), 560, 360, .9, 0),
        p(coin(26), 610, 150)], bg=1)


def sfin():  # financiamento SAC/Price: house + descending stairs
    return scene("br-financiamento-sac-price", [
        shadow(290, G, 120), p(house(220), 290, G),
        p(stairs(5, 230, 170, down=True), 540, G), p(coin(22), 470, 190), p(key_icon(), 660, 160, .8)], bg=3)


def s503020():  # 50/30/20: pie + three jars
    return scene("br-orcamento-50-30-20", [
        shadow(270, G, 100), p(pie(115, (.5, .3, .2)), 270, 250),
        p(jar(130, C["ind2"], .8), 460, G), p(jar(110, C["coral"], .55), 560, G), p(jar(90, C["sky"], .4), 650, G)], bg=0)


def srenda():  # renda per capita: house + faceless family + coins split
    return scene("br-renda-per-capita", [
        shadow(250, G, 110), p(house(200, roof=C["ind2"]), 250, G),
        shadow(450, G, 110), p(family(), 450, G, .85),
        p(coin(22), 590, 170), p(coin(22), 640, 140), p(coin(22), 690, 170), p(coin_stack(2, 30, 9, 12), 640, G)], bg=5)


def scr():  # CR media ponderada: books + bar chart + grad cap
    return scene("br-cr-media-ponderada", [
        shadow(290, G, 110), p(books(200), 290, G),
        p(grad_cap(170), 290, 210, .9, -6),
        p(chart_card(200, 150, "bars"), 530, 290, 1, 4), shadow(530, G, 90)], bg=2)


def ssisu():  # nota enem sisu: weighted scale (exam sheet vs books) + grad cap
    (l, r), _ = scales_pans(300, -9, 170)
    return scene("br-nota-enem-sisu", [
        shadow(400, G, 130), p(scales(300, -9, 170), 400, 380),
        p(doc(84, 108, 3, check=False), 400 + l[0], 380 + l[1] - 54, 1, -4), p(answer_card(70, 86, 4), 400 + l[0] + 16, 380 + l[1] - 40, .9, 8), p(books(90), 400 + r[0], 380 + r[1] + 2, .8),
        p(grad_cap(140), 620, 150, .7, 10), p(star(16), 190, 130)], bg=4)


def snecess():  # nota necessaria enem: mountain flag + answer card + ladder
    return scene("br-nota-necessaria-enem", [
        shadow(340, G, 170), p(mountain_flag(330), 340, G),
        p(answer_card(130, 160, 7), 590, 290, 1, 6), shadow(590, G, 60)], bg=1)


def sovu():  # ovulacao: cycle ring + flower
    return scene("br-ovulacao", [
        p(cycle_ring(120), 330, 225), p(flower(50, C["pink"], C["gold"]), 330, 225),
        p(calendar(140, 140, mark=(1, 2), marks2=((1, 1), (1, 3))), 560, 270, 1, 6), shadow(560, G, 70)], bg=6)


def sexp():  # expectativa de vida: heart + pulse + hourglass
    return scene("br-expectativa-vida", [
        p(pulse_line(560, C["ind2"]), 400, 240),
        p(heart(80, C["coral"]), 300, 230), shadow(540, G, 60), p(hourglass(190), 540, 290), sparkle(170, 130, 14, C["white"])], bg=3)


def sdatas():  # dias entre datas: two calendars + arrow
    return scene("br-dias-entre-datas", [
        shadow(240, G, 80), p(calendar(150, 150, mark=(0, 1)), 240, 280, 1, -6),
        shadow(560, G, 80), p(calendar(150, 150, mark=(3, 2), band=C["vio"]), 560, 280, 1, 6),
        f'<path d="M330 170q70 -70 140 0" fill="none" stroke="{C["coral"]}" stroke-width="10" stroke-dasharray="16 12" stroke-linecap="round"/>',
        f'<path d="M455 150l24 26l-34 6z" fill="{C["coral"]}"/>'], bg=0)


def snatal():  # dias para o natal: tree + gifts + snow
    return scene("br-dias-natal", [
        shadow(330, G, 110), p(xmas_tree(250), 330, 380),
        p(gift(100), 500, G), p(gift(70, C["coral"], C["paper"]), 590, G), p(hourglass(110), 180, 320),
        *[f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>' for x, y in [(120, 80), (540, 70), (680, 140), (450, 120), (230, 160), (720, 60)]]], bg=7)


def scron():  # cronometro: stopwatch + flags
    flag = f'<path d="M0 0v-120" stroke="{C["ink"]}" stroke-width="6"/><path d="M3 -120h70v44h-70z" fill="{C["ind"]}"/><path d="M3 -120h18v11h-18zM39 -120h18v11h-18zM21 -109h18v11h-18zM57 -109h16v11h-16zM3 -98h18v11h-18zM39 -98h18v11h-18zM21 -87h18v11h-18zM57 -87h16v11h-16z" fill="#fff"/>'
    return scene("br-cronometro", [
        shadow(380, G, 110), p(stopwatch(120), 380, 250),
        p(flag, 580, G), p(arrow(100, C["coral"], 0, 12), 190, 230, .8), p(arrow(70, C["lav"], 0, 10), 170, 280, .8)], bg=5)


def spalavras():  # contador de palavras: word blocks + magnifier + tally
    return scene("br-contador-palavras", [
        p(word_blocks(320, 220), 360, 230, 1, -3),
        p(magnifier(60), 560, 290), p(tally(4), 170, 340, .8), p(pencil(150), 620, 140, .7, 30)], bg=1, ground=False)


def spix():  # QR pix: phone with QR + coins + bolt
    return scene("br-qr-code-pix", [
        shadow(340, G, 80), p(phone(170, 290, p(qr(120, 8), 0, -10)), 340, 240),
        p(coin(30), 520, 190), p(coin(24), 560, 270), p(bolt(70, C["vio2"]), 460, 120, 1, 16), p(banknote(120, 60), 590, 350, 1, -8)], bg=4, ground=True)


def ssalmin():  # salario minimo 2027: banknote stack + up arrow + calendar
    return scene("br-salario-minimo-2027", [
        shadow(320, G, 120), p(banknote(220, 110, C["ind2"]), 320, 350), p(banknote(220, 110, C["sky"]), 320, 310, 1, -4), p(banknote(220, 110, C["vio2"]), 320, 265, 1, 3),
        p(arrow(160, C["coral"], -50, 20), 520, 230), p(calendar(110, 110, mark=(0, 0)), 620, 320, 1, 6)], bg=2)


def shoro():  # horoscopo chines 2027: lantern + zodiac wheel + clouds
    return scene("br-horoscopo-chines-2027", [
        p(zodiac_wheel(130), 390, 225),
        p(lantern(140), 190, 210), p(lantern(110, C["vio2"]), 610, 190),
        p(cloud(140, C["lav2"]), 640, 370), p(cloud(120, C["lav2"]), 160, 390)], bg=7, ground=False)


def skpop():  # kpop compatibilidade: mic + hearts + notes
    return scene("br-compatibilidade-kpop", [
        p(heart(70, C["pink"]), 270, 230, 1, -12), p(heart(70, C["vio2"]), 360, 250, 1, 12),
        shadow(540, G, 60), p(mic(), 540, 300), p(note(80, C["ind2"]), 660, 170), p(note(70, C["coral"]), 180, 120), p(star(16, C["gold"]), 420, 110)], bg=6)


def key_icon():
    return (f'<circle r="30" fill="{C["gold"]}"/><circle r="12" fill="{C["paper"]}"/>'
            f'<path d="M26 10l70 40M70 36l-10 18M84 44l-10 18" stroke="{C["gold"]}" stroke-width="12" stroke-linecap="round"/>')


# ---- exams
def senem1():  # ENEM day 1: exam sheet + book + clock
    return scene("br-enem-1-dia", [
        shadow(290, G, 100), p(exam_sheet(190, 250), 290, 260, 1, -5),
        p(answer_card(150, 190, 1), 460, 280, 1, 6), shadow(460, G, 70),
        p(alarm_clock(56), 630, 310), p(books(130), 160, G, .7)], bg=0)


def senem2():  # ENEM day 2: exam with graph + compass + atom
    return scene("br-enem-2-dia", [
        shadow(320, G, 100), p(exam_sheet(190, 250, figure="graph"), 320, 260, 1, 4),
        p(triangle_ruler(150), 500, 300, 1, 0), p(compass_tool(), 610, 270, .8, 14), p(atom(60), 160, 170)], bg=4)


def sredacao():  # redacao: lined paper w/ handwriting + pen + inkpot
    return scene("br-enem-redacao", [
        shadow(340, G, 120), p(lined_paper(250, 290), 340, 245, 1, -4),
        p(pen(240), 530, 240, 1, -50), shadow(600, G, 60), p(ink_pot(), 610, G)], bg=1)


def senamed():  # Enamed (medicine): stethoscope + clipboard cross
    return scene("br-enamed", [
        shadow(320, G, 100), p(clipboard(190, 250, cross=True), 320, 260, 1, -5),
        p(stethoscope(), 520, 250, 1.05), p(heart(30, C["coral"]), 640, 130), p(pulse_line(160, C["lav"]), 600, 380, .8)], bg=3, ground=True)


def sencceja():  # Encceja: diploma + grad cap + answer card
    return scene("br-encceja", [
        shadow(290, G, 90), p(answer_card(150, 190, 11), 290, 280, 1, -6),
        p(grad_cap(190), 500, 200, 1, 6), p(scroll_diploma(220), 510, 340, .9, -6), sparkle(640, 110, 14, C["gold"])], bg=5)


SCENES = [
    ("/br/decimo-terceiro-calculadora.html", "br-13-salario", s13),
    ("/br/salario-liquido.html", "br-salario-liquido", ssal),
    ("/br/calculadora-ferias.html", "br-ferias", sfer),
    ("/br/calculadora-hora-extra.html", "br-hora-extra", shora),
    ("/br/calculadora-rescisao.html", "br-rescisao", sresc),
    ("/br/calculadora-seguro-desemprego.html", "br-seguro-desemprego", sseg),
    ("/br/calculadora-adicional-noturno.html", "br-adicional-noturno", snot),
    ("/br/calculadora-insalubridade.html", "br-insalubridade", sins),
    ("/br/calculadora-periculosidade.html", "br-periculosidade", sper),
    ("/br/calculadora-horas-trabalhadas.html", "br-horas-trabalhadas", shtrab),
    ("/br/calculadora-das-mei.html", "br-das-mei", sdas),
    ("/br/calculadora-imposto-dividendos.html", "br-imposto-dividendos", sdiv),
    ("/br/calculadora-imposto-minimo-altas-rendas.html", "br-imposto-minimo-altas-rendas", sirpfm),
    ("/br/calculadora-inflacao.html", "br-inflacao", sinfl),
    ("/br/calculadora-juros-compostos.html", "br-juros-compostos", sjc),
    ("/br/calculadora-juros-compostos-2.html", "br-juros-compostos-aportes", sjc2),
    ("/br/calculadora-cdb-poupanca.html", "br-cdb-poupanca", scdb),
    ("/br/calculadora-meta-de-economia.html", "br-meta-de-economia", smeta),
    ("/br/calculadora-reserva-de-emergencia.html", "br-reserva-de-emergencia", sres),
    ("/br/calculadora-aposentadoria.html", "br-aposentadoria", sapos),
    ("/br/calculadora-orcamento-viagem.html", "br-orcamento-viagem", sviag),
    ("/br/calculadora-gasto-combustivel.html", "br-gasto-combustivel", scomb),
    ("/br/calculadora-consumo-energia.html", "br-consumo-energia", senerg),
    ("/br/calculadora-consumo-energia-2.html", "br-consumo-energia-aparelho", senerg2),
    ("/br/calculadora-desconto.html", "br-desconto", sdesc),
    ("/br/calculadora-quitar-dividas.html", "br-quitar-dividas", sdiv2),
    ("/br/financiamento-sac-price.html", "br-financiamento-sac-price", sfin),
    ("/br/orcamento-50-30-20.html", "br-orcamento-50-30-20", s503020),
    ("/br/calculadora-renda-per-capita.html", "br-renda-per-capita", srenda),
    ("/br/calculadora-cr-media-ponderada.html", "br-cr-media-ponderada", scr),
    ("/br/calculadora-nota-enem-sisu.html", "br-nota-enem-sisu", ssisu),
    ("/br/calculadora-nota-necessaria-enem.html", "br-nota-necessaria-enem", snecess),
    ("/br/calculadora-ovulacao.html", "br-ovulacao", sovu),
    ("/br/calculadora-expectativa-vida.html", "br-expectativa-vida", sexp),
    ("/br/calcular-dias-entre-datas.html", "br-dias-entre-datas", sdatas),
    ("/br/quantos-dias-faltam-natal.html", "br-dias-natal", snatal),
    ("/br/cronometro-online.html", "br-cronometro", scron),
    ("/br/contador-de-palavras.html", "br-contador-palavras", spalavras),
    ("/br/gerador-qr-code-pix.html", "br-qr-code-pix", spix),
    ("/br/salario-minimo-2027.html", "br-salario-minimo-2027", ssalmin),
    ("/br/horoscopo-chines-2027.html", "br-horoscopo-chines-2027", shoro),
    ("/br/teste-compatibilidade-kpop.html", "br-compatibilidade-kpop", skpop),
    ("exam:br/enem-1-dia", "br-enem-1-dia", senem1),
    ("exam:br/enem-2-dia", "br-enem-2-dia", senem2),
    ("exam:br/enem-redacao", "br-enem-redacao", sredacao),
    ("exam:br/enamed", "br-enamed", senamed),
    ("exam:br/encceja", "br-encceja", sencceja),
]
