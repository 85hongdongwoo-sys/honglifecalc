"""/br/calculadora-desconto.html (2026-12-15) — português (Brasil), calculadora de desconto.

Calculadora (IDs pr, d1, d2, tx mantidos):
- Mesma fórmula do original: final = preço × (1 − d1) × (1 − d2) × (1 + acréscimo); economia = preço × (1 + acréscimo) − final.
- Descontos limitados a 0–100% (antes 120% dava preço negativo); mostra também preço após o 1º desconto,
  valor de cada desconto e o desconto total efetivo (1 − (1−d1)(1−d2)).

Fontes oficiais, verificadas em 15/12/2026:
- Lei 13.455/2017 art. 1º: autoriza diferenciação de preços em função do prazo ou do instrumento de pagamento; nula cláusula que proíba.
  https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2017/lei/l13455.htm
- Lei 10.962/2004 art. 5º (divergência de preços: consumidor paga o menor) e art. 5º-A (informar descontos por prazo/meio de pagamento
  em local e formato visíveis; infração sujeita ao CDC). https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.962.htm
- CDC, Lei 8.078/1990 (compilado): art. 30 (oferta obriga), art. 35 I (exigir cumprimento da oferta), art. 37 §1º (publicidade enganosa),
  art. 49 (7 dias para desistir de compra fora do estabelecimento). https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm
- Selic 13,75% a.a. (BCB, comunicado do Copom, https://www.bcb.gov.br/en/pressdetail/2695/nota) — usada só como régua na comparação à vista × parcelado.
Não usado: regras estaduais/Procon específicas de Black Friday, tarifas de cartão, prazos de reembolso.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/br/calculadora-desconto.html'
CHK = '15 de dezembro de 2026'


def fin(p, d1, d2=0, tx=0):
    f = p * (1 - d1 / 100) * (1 - d2 / 100) * (1 + tx / 100)
    return f, p * (1 + tx / 100) - f, 1 - (1 - d1 / 100) * (1 - d2 / 100)


def R(x):
    return 'R$ ' + f'{x + 1e-9:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def pc(x, d=1):
    s = f'{x * 100:.{d}f}'.replace('.', ',')
    return (s[:-2] if s.endswith(',0') else s) + '%'


def irr(pv, pmt, n, first=1):
    lo, hi = 1e-9, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        v = sum(pmt / (1 + mid) ** k for k in range(first, first + n))
        lo, hi = (mid, hi) if v > pv else (lo, mid)
    return lo


form = ('<form class="card" id="form" onsubmit="return false"><h2>Seus dados</h2>'
        '<label class="f"><span>Preço original (R$)</span><input id="pr" inputmode="decimal" value="550"></label>'
        '<label class="f"><span>Desconto (%)</span><input id="d1" inputmode="decimal" value="30"></label>'
        '<label class="f"><span>Desconto extra (%)</span><input id="d2" inputmode="decimal" value="10"><small>Cupom, Pix ou "mais 10% no carrinho". Deixe 0 se não tiver.</small></label>'
        '<label class="f"><span>Acréscimo (%, ex.: frete ou taxa)</span><input id="tx" inputmode="decimal" value="0"></label></form>')

calc = r'''function calc(){const p=num('pr'),c=x=>Math.min(100,Math.max(0,x)),a=c(num('d1'))/100,b=c(num('d2'))/100,t=num('tx')/100,p1=p*(1-a),f=p1*(1-b)*(1+t),e=1-(1-a)*(1-b);
 return big(O.fin,mf2(f),O.sav+': '+mf2(p*(1+t)-f))+kv([[O.eff,pc(e,1)],['Preço após o 1º desconto',mf2(p1)],['Valor do 1º desconto',mf2(p*a)],['Valor do desconto extra',mf2(p1*b)]].concat(t?[['Acréscimo',mf2(p1*(1-b)*t)]]:[]))}'''

A = fin(550, 30, 10)
ex_raw = [
    ('Exemplo padrão: liquidação + cupom', 550, 30, 10, 0),
    ('Tênis com 15% de desconto', 199.90, 15, 0, 0),
    ('Celular com 10% no Pix', 2499, 10, 0, 0),
    ('Metade do preço', 89.90, 50, 0, 0),
    ('20% off, mas com 5% de frete', 300, 20, 0, 5),
    ('Dois cupons de 20%', 1000, 20, 20, 0),
]
ex = []
for nm, p, a, b, t in ex_raw:
    f, s, e = fin(p, a, b, t)
    print(nm, round(f, 4), round(s, 4), round(e, 4))
    ex.append([nm, R(p), (f'{a}% + {b}%' if b else f'{a}%') + (f' (+{t}%)' if t else ''), pc(e), R(s), R(f)])

i8 = irr(1104, 120, 10); i8a = (1 + i8) ** 12 - 1
i5 = irr(1140, 120, 10); i5a = (1 + i5) ** 12 - 1
i8b = irr(1104, 120, 10, 0); i8ba = (1 + i8b) ** 12 - 1
print('irr', i8, i8a, i5, i5a, i8b, i8ba)
rev = 340 / (1 - .15)
lv3 = 1 / 3

quick = table(['Preço', '10%', '15%', '20%', '30%', '50%'],
              [[R(p)] + [R(p * (1 - d / 100)) for d in (10, 15, 20, 30, 50)] for p in (50, 100, 199.90, 500, 1000, 2500)])

combo = table(['Descontos somados', 'Parece', 'Desconto real', 'R$ 1.000 vira'],
              [[f'{a}% + {b}%', f'{a + b}%', pc(fin(1, a, b)[2]), R(fin(1000, a, b)[0])] for a, b in ((10, 10), (20, 10), (30, 10), (30, 20), (50, 20), (50, 50))])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Preço com desconto = preço × (1 − desconto ÷ 100). Dois descontos seguidos não se somam: '
       f'30% e depois mais 10% sobre R$ 550 dão <b>{R(A[0])}</b>, um desconto total de 37%, não 40%. '
       'Desde a Lei 13.455/2017 a loja pode cobrar menos no Pix ou à vista, desde que informe o desconto de forma visível.</p>')

FAQ = [
    ('Como calcular desconto de porcentagem?',
     'Multiplique o preço pelo percentual e divida por 100; esse é o valor do desconto. Depois subtraia do preço. R$ 199,90 com 15%: 199,90 × 15 ÷ 100 = R$ 29,99 de desconto, preço final R$ 169,92. '
     'O atalho é multiplicar direto por 0,85.'),
    ('30% mais 10% de desconto dá 40%?',
     f'Não. O segundo desconto é calculado sobre o preço já reduzido. R$ 550 com 30% ficam R$ 385; mais 10% sobre R$ 385 dá {R(A[0])}. O desconto total é de 37%.'),
    ('Como descobrir o preço original a partir do preço com desconto?',
     f'Divida o preço com desconto por (1 − desconto). Se você pagou R$ 340 com 15% off, o preço cheio era 340 ÷ 0,85 = {R(rev)}. Não some 15% de volta: 340 × 1,15 dá R$ 391, que está errado.'),
    ('Como saber quantos por cento de desconto eu ganhei?',
     'Divida o valor economizado pelo preço original e multiplique por 100. Um produto de R$ 250 que sai por R$ 200 teve R$ 50 de desconto: 50 ÷ 250 × 100 = 20%.'),
    ('A loja pode dar desconto só no Pix ou no dinheiro?',
     'Pode. A Lei 13.455/2017 autoriza preços diferentes conforme o prazo ou o meio de pagamento. A Lei 10.962/2004 (art. 5º-A) exige que o desconto seja informado em local e formato visíveis ao consumidor.'),
    ('Vale mais o desconto à vista ou parcelar sem juros?',
     f'Compare o desconto com o rendimento que o dinheiro teria. R$ 1.200 em 10x de R$ 120 contra R$ 1.104 no Pix (8% off) equivalem a juros de {pc(i8, 2)} ao mês, ou {pc(i8a)} ao ano. '
     'Como isso é mais do que a Selic de 13,75% ao ano, o desconto vence.'),
    ('Se a etiqueta mostra um preço e o caixa cobra outro, qual vale?',
     'O menor. A Lei 10.962/2004, art. 5º, diz que, havendo divergência de preços para o mesmo produto, o consumidor pagará o menor deles.'),
    ('O que é a "metade do dobro" na Black Friday?',
     'É subir o preço antes da promoção para anunciar um desconto que não existe. Pelo Código de Defesa do Consumidor (art. 37, §1º), publicidade total ou parcialmente falsa é enganosa. Guarde prints do preço nas semanas anteriores; eles servem de prova no Procon.'),
    ('Comprei com desconto pela internet e me arrependi. Posso devolver?',
     'Sim. O art. 49 do Código de Defesa do Consumidor dá 7 dias para desistir de compras feitas fora da loja física, contados da assinatura ou do recebimento. Produto em promoção não perde esse direito.'),
    ('"Leve 3, pague 2" é quanto de desconto?',
     f'Você paga 2 de 3 unidades, então o desconto é de {pc(lv3)} por unidade. Só vale a pena se você realmente for usar as três.'),
]

SRC = (f'<p class="note">Fontes (consultadas em {CHK}): '
       '<a href="https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2017/lei/l13455.htm" rel="nofollow">Lei nº 13.455/2017</a>; '
       '<a href="https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.962.htm" rel="nofollow">Lei nº 10.962/2004</a>; '
       '<a href="https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm" rel="nofollow">Código de Defesa do Consumidor (Lei nº 8.078/1990)</a>; '
       '<a href="https://www.bcb.gov.br/en/pressdetail/2695/nota" rel="nofollow">Banco Central – comunicado do Copom (Selic 13,75% a.a.)</a>. '
       'Todos os exemplos foram calculados com a fórmula desta calculadora. Preços dos exemplos são ilustrativos. Isto não é orientação jurídica.</p>')

ART = BOX + f'''<h2 id="como">Como calcular o preço com desconto</h2>
<p>Desconto é uma parte do preço que você deixa de pagar. Quando a etiqueta diz "20% off", a loja tira 20 de cada 100 reais. Você paga os outros 80.</p>
<p>A conta mais rápida, inclusive de cabeça, é multiplicar o preço pelo que sobra. Com 20% de desconto, sobra 80%, então preço × 0,80. Com 15%, preço × 0,85. Com 30%, preço × 0,70. Um tênis de R$ 199,90 com 15% sai por 199,90 × 0,85 = <b>R$ 169,92</b>.</p>
<p>Se você quer saber o valor do desconto em reais, faça o caminho direto: preço × percentual ÷ 100. No mesmo tênis, 199,90 × 15 ÷ 100 = R$ 29,99. A calculadora mostra os dois números, o que você paga e o que economiza.</p>

<h2 id="dois">Dois descontos seguidos não se somam</h2>
<p>É a dúvida mais comum. A loja anuncia "30% em toda a loja" e, no carrinho, aparece "mais 10% no Pix". Muita gente conta 40%. Não é.</p>
<p>O segundo desconto é aplicado em cima do preço que já baixou. Um produto de R$ 550 com 30% fica em R$ 385. Os 10% seguintes são de R$ 385, ou seja, R$ 38,50. Você paga {R(A[0])}. No total, o desconto foi de 37%. Se fossem 40% de verdade, o preço seria R$ 330.</p>
{combo}
<p>A ordem não muda nada: 10% e depois 30% dá o mesmo resultado que 30% e depois 10%. O que muda é quando o desconto é aplicado sobre o preço cheio duas vezes, o que é raro. Na dúvida, pergunte no caixa ou confira o valor final antes de pagar.</p>

<h2 id="exemplos">Exemplos com preços comuns</h2>
<p>Todas as linhas foram calculadas com a fórmula desta calculadora. O acréscimo, quando aparece, entra depois do desconto, como um frete cobrado em percentual.</p>
<div id="ex-table">{table(['Situação', 'Preço original', 'Desconto', 'Desconto total', 'Você economiza', 'Você paga'], ex)}</div>
<p>Repare na linha do frete. Um produto de R$ 300 com 20% sai por R$ 240, mas 5% de frete sobre esse valor leva o total a R$ 252. Na prática, o desconto caiu de 20% para 16%. Em loja on-line, o desconto só vale a pena se você olhar o total com frete.</p>
<p>Os dois cupons de 20% ilustram o efeito do desconto em cima de desconto: R$ 1.000 viram R$ 640, desconto de 36%.</p>

<h2 id="tabela">Tabela rápida de descontos</h2>
<p>Para quem está na loja e quer só conferir de cabeça. Os valores já são o preço final.</p>
{quick}

<h2 id="pix">Desconto no Pix, à vista ou parcelado sem juros?</h2>
<p>Desde 2017 é permitido cobrar preços diferentes conforme a forma de pagamento. A Lei 13.455/2017 autoriza a diferença "em função do prazo ou do instrumento de pagamento" e anula contratos que tentem proibir isso. É por isso que tanta loja dá desconto no Pix ou no boleto.</p>
<p>Em troca, a loja tem uma obrigação. A Lei 10.962/2004, no art. 5º-A, manda informar esses descontos em local e formato visíveis. Se o desconto do Pix só aparece na última tela, depois de você digitar tudo, vale reclamar.</p>
<p>Mas qual escolher? "Parcelado sem juros" nunca é de graça de verdade: o desconto que você deixa de ganhar é o juro embutido. Veja um caso comum. Um produto de R$ 1.200 em 10x de R$ 120, primeira parcela em 30 dias, ou R$ 1.104 no Pix, com 8% de desconto.</p>
<p>Fazendo a conta de juros compostos, pagar parcelado em vez de pegar o desconto equivale a pagar {pc(i8, 2)} ao mês, ou cerca de <b>{pc(i8a)} ao ano</b>. Se a primeira parcela for paga no ato, sobe para {pc(i8ba)} ao ano. A Selic, que serve de régua para os investimentos mais seguros, está em 13,75% ao ano, segundo o Banco Central. Nenhuma aplicação comum rende tanto quanto esse desconto.</p>
<p>Com desconto menor a conclusão muda. Se o Pix desse só 5% (R$ 1.140), o juro embutido seria de {pc(i5a)} ao ano, abaixo da Selic. Aí, para quem tem o dinheiro aplicado, parcelar pode compensar, desde que as parcelas caibam no orçamento sem aperto.</p>
<p>Uma opinião sincera: se você não tem o dinheiro e vai parcelar para "esticar", o desconto à vista nem entra na conversa. O importante é não pagar juros de cartão depois.</p>

<h2 id="original">Achar o preço original e o percentual</h2>
<p>Às vezes você só tem o preço com desconto e quer saber quanto custava. Divida pelo que sobrou. Pagou R$ 340 com 15% de desconto? 340 ÷ 0,85 = {R(rev)}. Somar 15% de volta (340 × 1,15 = R$ 391) dá um número errado, porque os 15% eram sobre um valor maior.</p>
<p>Para saber de quantos por cento foi o desconto, divida a economia pelo preço cheio. Um item de R$ 250 que saiu por R$ 200 teve 50 ÷ 250 = 20% de desconto.</p>

<h2 id="direitos">Seus direitos em promoções</h2>
<p>O Código de Defesa do Consumidor (CDC) diz, no art. 30, que a oferta suficientemente precisa obriga quem a faz. Se a loja anunciou o preço com desconto, o art. 35 permite exigir o cumprimento da oferta. A promoção pode ter prazo e estoque limitados, mas essas condições precisam estar claras no anúncio.</p>
<p>Se a etiqueta da prateleira diz uma coisa e o caixa cobra outra, a Lei 10.962/2004, art. 5º, resolve: o consumidor paga o menor preço. Vale também quando o site mostra um preço e o carrinho outro.</p>
<p>A famosa "metade do dobro", aumentar o preço antes da Black Friday para anunciar um desconto falso, é publicidade enganosa pelo art. 37, §1º, do CDC. Para se proteger, salve prints do preço semanas antes. Muitas pessoas usam o histórico de preços dos comparadores para isso.</p>
<p>Comprou pela internet ou pelo telefone? O art. 49 do CDC dá 7 dias para desistir, contados do recebimento. Produto em promoção também entra nessa regra. Na loja física, a troca depende da política da loja, exceto se houver defeito.</p>
<p>Se a loja não resolver, o caminho é o Procon do seu estado ou a plataforma consumidor.gov.br, que reúne empresas que se comprometem a responder reclamações.</p>

<h2 id="promocoes">Promoções que confundem</h2>
<p>"Leve 3, pague 2" é um desconto de {pc(lv3)} por unidade. "Leve 2, a segunda sai pela metade" dá 25% sobre o par. "Até 70% off" quer dizer que só alguns itens chegam a 70%; a maioria fica bem abaixo.</p>
<p>Cashback também não é desconto no preço. Ele volta depois, muitas vezes como crédito para usar na mesma loja. Para comparar com um desconto direto, trate o cashback como dinheiro que você só recebe se cumprir as regras.</p>
<p>E o clássico: "de R$ 199,90 por R$ 149,90". Isso dá R$ 50 de desconto, 25%. Use a calculadora para confirmar se o percentual anunciado bate com os preços.</p>
<h2 id="faq" style="margin-top:22px">Perguntas frequentes sobre desconto</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Calculadora de desconto – preço final, desconto duplo e Pix'
DESC = ('Calcule o preço com desconto, quanto você economiza e o desconto real de dois descontos seguidos (30% + 10% = 37%). '
        'Com exemplos e regras do CDC.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Por', 'Hong Life Calculators'), ('Verificado em', CHK), ('Fontes', 'Planalto (CDC, Leis 10.962 e 13.455), Banco Central')],
            [('form', 'Calculadora'), ('como', 'Como calcular'), ('dois', 'Dois descontos'), ('exemplos', 'Exemplos'),
             ('tabela', 'Tabela rápida'), ('pix', 'Pix x parcelado'), ('original', 'Preço original'), ('direitos', 'Seus direitos'),
             ('promocoes', 'Promoções que confundem'), ('faq', 'Perguntas frequentes')],
            'Nesta página', views=('#ex-table', 'pt'))
    print(out)
