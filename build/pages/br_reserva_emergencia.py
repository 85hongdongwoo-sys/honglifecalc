"""/br/calculadora-reserva-de-emergencia.html (2026-12-15) — português do Brasil, reserva de emergência.

Calculadora (IDs ex, mo, hv, sv mantidos):
- Valores padrão eram de outra realidade (gastos de R$ 14.000) → R$ 4.000 de gastos, 6 meses, R$ 5.000 guardados, R$ 600/mês.
- Resultado agora mostra também anos+meses, quanto da meta já está guardado (%) e a meta em salários mínimos.
- Mensagem "a dívida nunca acaba" (texto de calculadora de dívida) → mensagem de poupança (o patch_save_never.py
  corrigia isso só no deploy; aqui o calc novo já traz o texto certo).

Fontes oficiais, verificadas em 15/12/2026:
- Decreto nº 12.797/2025 (Planalto): salário mínimo R$ 1.621,00 a partir de 1º/1/2026 (diário R$ 54,04; hora R$ 7,37).
  https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/decreto/d12797.htm
- Agência Brasil (EBC), 09/12/2026: Copom manteve a Selic em 13,75% a.a. por unanimidade, segunda manutenção seguida.
  https://agenciabrasil.ebc.com.br/economia/noticia/2026-12/copom-mantem-juros-basicos-em-1375-ao-ano-por-segunda-vez-seguida
  (bcb.gov.br só abre com JavaScript; comunicado do BC: https://www.bcb.gov.br/en/pressdetail/2695/nota)
- Lei nº 8.177/1991, art. 12 (redação vigente): poupança = TR + 0,5% ao mês enquanto a meta Selic for superior a 8,5% a.a.;
  senão 70% da meta Selic. https://www.planalto.gov.br/ccivil_03/leis/l8177.htm
- FGC, material de dezembro/2025: até R$ 250 mil por CPF/CNPJ por instituição ou conglomerado; teto de R$ 1 milhão em 4 anos;
  cobre conta corrente, poupança, CDB/RDB, LCI, LCA etc.; não cobre fundos de investimento.
  https://fgc.org.br/documents/d/guest/material-para-corretoras_versao-dezembro2025
- Tesouro Direto, Regras e Regulamento: IR regressivo 22,5/20/17,5/15 %; IOF só nos primeiros 30 dias; custódia 0,20% a.a.,
  Tesouro Selic isento até R$ 10.000 por CPF; resgate em dia útil 9h30–13h → dinheiro às 13h do mesmo dia.
  https://www.tesourodireto.com.br/sobre-o-tesouro/regras-e-regulamento
- Tesouro Direto, Tesouro Reserva: via Banco do Brasil, rende Selic, mínimo R$ 1, opera quase 24h/7 (fora 0h–1h).
  https://www.tesourodireto.com.br/tesouro-reserva
- MTE, valores do Seguro-Desemprego 2026: até R$ 2.222,17 → ×0,8; R$ 2.222,18–3.703,99 → (excedente×0,5)+R$ 1.777,74;
  acima → R$ 2.518,65; piso R$ 1.621,00.
  https://www.gov.br/trabalho-e-emprego/pt-br/noticias-e-conteudo/2026/janeiro/mte-reajusta-valores-do-beneficio-seguro-desemprego
- Lei nº 7.998/1990, arts. 3º e 4º: carência 12 meses nos últimos 18 (1ª), 9 nos últimos 12 (2ª), 6 meses (demais);
  3 a 5 parcelas conforme meses trabalhados nos últimos 36. https://www.planalto.gov.br/ccivil_03/leis/l7998.htm
Não usado (não verificado hoje em fonte oficial): TR do mês, IPCA de novembro fechado, data da próxima reunião do Copom,
taxas de CDB de bancos.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from math import ceil
from enrich_lib import build, table, add_top

P = '/br/calculadora-reserva-de-emergencia.html'
CHK = '15 de dezembro de 2026'
SM = 1621.0

form = ('<form class="card" id="form" onsubmit="return false"><h2>Seus dados</h2>'
        '<label class="f"><span>Gastos mensais (R$)</span><input id="ex" inputmode="decimal" value="4.000"></label>'
        '<label class="f"><span>Meses a cobrir</span><input id="mo" inputmode="decimal" value="6"></label>'
        '<label class="f"><span>Já guardado (R$)</span><input id="hv" inputmode="decimal" value="5.000"></label>'
        '<label class="f"><span>Consegue guardar por mês (R$)</span><input id="sv" inputmode="decimal" value="600"></label></form>')

calc = r'''function calc(){const e=num('ex'),mo=num('mo'),h=num('hv'),s=num('sv'),t=e*mo,g=Math.max(0,t-h),m=s>0?Math.ceil(g/s):-1;
 if(!e||!mo)return big(O.t,'—','Informe os gastos mensais e os meses');
 const ym=k=>{const a=Math.floor(k/12),b=k%12;return (a?a+(a>1?' anos':' ano'):'')+(a&&b?' e ':'')+(b?b+(b>1?' meses':' mês'):'')};
 const rows=[['Meses para atingir',g?(m<0?'Com esse valor mensal a meta não é alcançada':nn(m,0)+(m>=12?' ('+ym(m)+')':'')):'0'],
  ['Já guardado',pc(Math.min(1,h/t),0)+' da meta'],['Meta em salários mínimos (R$ 1.621)',nn(t/1621,1)]];
 return big(O.t,mf(t),g?O.gap+': '+mf(g):O.done)+kv(rows)}'''


def brl(x, d=2):
    s = f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return 'R$ ' + s


def n(x, d=0):
    return f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def res(e, mo, h, s):
    t = e * mo; g = max(0, t - h); m = ceil(g / s) if s > 0 else -1
    return t, g, m


def ym(k):
    a, b = divmod(k, 12)
    parts = []
    if a: parts.append(f'{a} ano' + ('s' if a > 1 else ''))
    if b: parts.append(f'{b} ' + ('meses' if b > 1 else 'mês'))
    return ' e '.join(parts) if parts else '0'


def seguro(sal):
    if sal <= 2222.17: v = sal * 0.8
    elif sal <= 3703.99: v = (sal - 2222.17) * 0.5 + 1777.74
    else: v = 2518.65
    return max(v, SM)


A = res(4000, 6, 5000, 600)
B = res(2500, 3, 0, 250)
C = res(6000, 12, 20000, 1500)
D = res(3200, 6, 0, 400)
E = res(8000, 6, 30000, 2000)
F = res(1621, 6, 1000, 162.10)
for x in (A, B, C, D, E, F): print(x)

ex_rows = [
    ['CLT, família pequena', brl(4000, 0), '6', brl(5000, 0), brl(600, 0), brl(A[0], 0), brl(A[1], 0), f'{A[2]} ({ym(A[2])})'],
    ['Solteiro, primeiro emprego', brl(2500, 0), '3', 'R$ 0', brl(250, 0), brl(B[0], 0), brl(B[1], 0), f'{B[2]} ({ym(B[2])})'],
    ['Autônomo / PJ', brl(6000, 0), '12', brl(20000, 0), brl(1500, 0), brl(C[0], 0), brl(C[1], 0), f'{C[2]} ({ym(C[2])})'],
    ['Casal começando do zero', brl(3200, 0), '6', 'R$ 0', brl(400, 0), brl(D[0], 0), brl(D[1], 0), f'{D[2]} ({ym(D[2])})'],
    ['Renda alta, já adiantado', brl(8000, 0), '6', brl(30000, 0), brl(2000, 0), brl(E[0], 0), brl(E[1], 0), f'{E[2]} ({ym(E[2])})'],
    ['Vive com um salário mínimo', brl(1621), '6', brl(1000, 0), brl(162.10), brl(F[0]), brl(F[1]), f'{F[2]} ({ym(F[2])})'],
]

sal_rows = []
for sal in (1621, 2000, 2800, 3500, 5000):
    sd = seguro(sal)
    sal_rows.append([brl(sal), brl(sd), brl(sd * 3, 0), brl(sd * 5, 0)])

poup_ano = (1.005 ** 12 - 1) * 100

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Reserva de emergência = gasto mensal × número de meses. Com R$ 4.000 de gastos e 6 meses, a meta é '
       f'<b>{brl(A[0], 0)}</b>. Quem tem carteira assinada costuma mirar 3 a 6 meses; autônomo e PJ, 6 a 12. '
       'Em dezembro de 2026 a Selic está em 13,75% ao ano (decisão do Copom de 9/12), e o salário mínimo é R$ 1.621.</p>')

FAQ = [
    ('Qual o valor ideal da reserva de emergência?',
     f'Multiplique o que você gasta por mês pelo número de meses que quer cobrir. Gastando R$ 4.000, seis meses dão {brl(A[0], 0)}. '
     'Conte o custo de vida, não o salário: aluguel, contas, mercado, transporte, plano de saúde e parcelas que não dá para parar de pagar.'),
    ('Quantos meses de reserva eu preciso ter?',
     'Para quem é CLT, 3 a 6 meses é o ponto de partida comum, porque existe seguro-desemprego e FGTS em caso de demissão sem justa causa. '
     'Autônomo, MEI, PJ e quem tem renda variável não têm esses colchões e fazem bem em mirar 6 a 12 meses.'),
    ('Onde deixar a reserva de emergência?',
     'Em algo que você consiga sacar no mesmo dia ou no dia seguinte, sem perder dinheiro: Tesouro Selic, CDB com liquidez diária de banco grande, '
     'conta remunerada coberta pelo FGC ou a própria poupança. Ação, fundo imobiliário e cripto não servem para isso, porque podem estar em baixa justo quando você precisar.'),
    ('Poupança ou Tesouro Selic para a reserva?',
     f'Com a Selic em 13,75% ao ano, a poupança paga 0,5% ao mês mais a TR, cerca de {n(poup_ano, 2)}% ao ano mais TR, sem imposto. '
     'O Tesouro Selic acompanha a Selic, mas paga IR de 22,5% a 15% sobre o rendimento conforme o prazo. Mesmo com o imposto, ele costuma render mais que a poupança enquanto a Selic estiver alta.'),
    ('O FGC garante a minha reserva?',
     'Conta corrente, poupança, CDB, RDB, LCI e LCA têm garantia do FGC de até R$ 250 mil por CPF em cada instituição ou conglomerado, com teto de R$ 1 milhão em quatro anos. '
     'Fundos de investimento não têm. O Tesouro Selic não entra no FGC porque é título do governo federal.'),
    ('Quanto tempo demora para juntar a reserva?',
     f'Divida o que falta pelo que você consegue guardar por mês e arredonde para cima. Faltando {brl(A[1], 0)} e guardando R$ 600, são {A[2]} meses. '
     'A calculadora não conta o rendimento, então na prática o prazo pode cair um pouco.'),
    ('Quem ganha um salário mínimo consegue montar reserva?',
     f'Consegue, devagar. Com gasto de R$ 1.621 e 6 meses, a meta é {brl(F[0])}. Guardando 10% do mínimo (R$ 162,10) e já tendo R$ 1.000, '
     f'são {F[2]} meses. Começar com uma meta de um mês só já tira a pessoa do cheque especial na primeira emergência.'),
    ('O seguro-desemprego substitui a reserva?',
     'Não. Em 2026 a parcela vai de R$ 1.621,00 a R$ 2.518,65, e são 3 a 5 parcelas, dependendo de quanto tempo você trabalhou. '
     'Para quem ganhava bem, a parcela cobre só parte do custo de vida, e ela só existe na demissão sem justa causa.'),
    ('Posso usar o FGTS como reserva de emergência?',
     'Só em parte. O saque do FGTS depende de situações previstas em lei, como a demissão sem justa causa. Para doença, conserto do carro ou um mês de renda baixa ele não ajuda. '
     'Trate o FGTS como um reforço, não como a reserva.'),
    ('Devo pagar dívidas antes de montar a reserva?',
     'Dívida cara primeiro, mas com uma reserva pequena junto. Cartão rotativo e cheque especial cobram muito mais do que qualquer aplicação rende. '
     'Um caminho sensato: junte um mês de gastos, quite o que tem juros altos e depois complete os outros meses.'),
]

SRC = (f'<p class="note">Fontes (verificadas em {CHK}): '
       '<a href="https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/decreto/d12797.htm" rel="nofollow">Decreto nº 12.797/2025 – salário mínimo</a>; '
       '<a href="https://agenciabrasil.ebc.com.br/economia/noticia/2026-12/copom-mantem-juros-basicos-em-1375-ao-ano-por-segunda-vez-seguida" rel="nofollow">Agência Brasil – Copom mantém Selic em 13,75% (9/12/2026)</a>; '
       '<a href="https://www.planalto.gov.br/ccivil_03/leis/l8177.htm" rel="nofollow">Lei nº 8.177/1991, art. 12 – rendimento da poupança</a>; '
       '<a href="https://fgc.org.br/documents/d/guest/material-para-corretoras_versao-dezembro2025" rel="nofollow">FGC – como funciona a garantia</a>; '
       '<a href="https://www.tesourodireto.com.br/sobre-o-tesouro/regras-e-regulamento" rel="nofollow">Tesouro Direto – regras e regulamento</a>; '
       '<a href="https://www.tesourodireto.com.br/tesouro-reserva" rel="nofollow">Tesouro Direto – Tesouro Reserva</a>; '
       '<a href="https://www.gov.br/trabalho-e-emprego/pt-br/noticias-e-conteudo/2026/janeiro/mte-reajusta-valores-do-beneficio-seguro-desemprego" rel="nofollow">MTE – valores do Seguro-Desemprego 2026</a>; '
       '<a href="https://www.planalto.gov.br/ccivil_03/leis/l7998.htm" rel="nofollow">Lei nº 7.998/1990</a>. '
       'Os exemplos usam a fórmula desta calculadora. Conteúdo informativo, não é recomendação de investimento.</p>')

ART = BOX + f'''<h2 id="conta">Como a conta é feita</h2>
<p>A calculadora faz três contas simples. Primeiro, multiplica o seu gasto mensal pelos meses que você quer cobrir: essa é a meta. Depois, tira o que você já tem guardado: isso é o que falta. Por fim, divide o que falta pelo valor que você consegue separar todo mês e arredonda para cima, porque meio mês não existe no calendário.</p>
<p>Com os números que aparecem ao abrir a página: R$ 4.000 por mês × 6 meses = <b>{brl(A[0], 0)}</b>. Você já tem R$ 5.000, então faltam {brl(A[1], 0)}. Guardando R$ 600 por mês, são {A[2]} meses, ou {ym(A[2])}.</p>
<p>Um detalhe que muda tudo: o número que entra no primeiro campo é o quanto você <i>gasta</i>, não o quanto ganha. Quem recebe R$ 5.000 e vive com R$ 3.500 precisa de reserva para R$ 3.500. E dá para cortar coisas numa emergência, como streaming, delivery e academia, então tem gente que calcula a reserva só com os gastos essenciais.</p>
<p>A conta não inclui rendimento. É de propósito: o prazo fica um pouco pessimista, e o que a aplicação render vira folga.</p>

<h2 id="meses">Três, seis ou doze meses?</h2>
<p>Não existe número mágico. O que pesa é a chance de ficar sem renda e quanto tempo você levaria para voltar a ter uma.</p>
<p>Quem trabalha com carteira assinada tem dois apoios se for demitido sem justa causa: o seguro-desemprego e o saque do FGTS com a multa paga pela empresa. Por isso 3 a 6 meses costuma bastar. Se o seu setor demora para contratar ou você é o único que sustenta a casa, vá para o lado dos 6.</p>
<p>Autônomo, MEI, PJ, comissionado e quem vive de freela não têm seguro-desemprego nem FGTS. A renda oscila e um mês ruim pode virar três. Aqui 6 meses é o mínimo razoável e 12 não é exagero.</p>
<p>Servidor público estável está do outro lado: o risco de perder a renda é baixo, e muitos se sentem bem com 3 meses. Ainda assim, doença, carro quebrado e conserto em casa acontecem com todo mundo.</p>
{table(['Situação', 'Meses sugeridos', 'Por quê'], [
    ['CLT em setor estável', '3 a 6', 'Seguro-desemprego e FGTS ajudam na demissão sem justa causa'],
    ['CLT, único provedor da família', '6', 'Mais gente depende da mesma renda'],
    ['Autônomo, MEI, PJ, freela', '6 a 12', 'Sem seguro-desemprego e com renda que varia'],
    ['Servidor público estável', '3', 'Risco baixo de perder a renda'],
    ['Aposentado', '3 a 6', 'Renda fixa, mas gastos com saúde podem subir de repente'],
])}

<h2 id="exemplos">Exemplos com números reais</h2>
<p>Todos calculados com a fórmula desta página. A última coluna mostra em quantos meses a meta é alcançada guardando o valor indicado, sem contar rendimento.</p>
<div id="ex-table">{table(['Perfil', 'Gasto/mês', 'Meses', 'Já tem', 'Guarda/mês', 'Meta', 'Falta', 'Meses até a meta'], ex_rows)}</div>
<p>O caso do autônomo assusta: {brl(C[0], 0)} de meta. Só que ele já começou com R$ 20.000 e guarda R$ 1.500, então chega lá em {ym(C[2])}. Quem está começando do zero, como o casal do quarto exemplo, leva {ym(D[2])} guardando R$ 400. Parece muito, mas a primeira parte da reserva já protege bastante.</p>
<p>Repare no exemplo de quem vive com um salário mínimo. A meta de seis meses é {brl(F[0])}, e guardando 10% do mínimo por mês são {F[2]} meses. É longo. Por isso vale dividir em etapas: primeiro um mês de gastos ({brl(1621)}), depois três, depois seis. Cada etapa já evita juros de cheque especial na hora do aperto.</p>

<h2 id="onde">Onde guardar: o que a lei e as regras dizem</h2>
<p>A reserva precisa de três coisas: poder sacar rápido, não perder valor de um dia para o outro e ter risco baixo. Rendimento vem em quarto lugar. Veja as opções mais usadas no Brasil e as regras oficiais de cada uma.</p>
<h3>Poupança</h3>
<p>O rendimento da poupança está na Lei nº 8.177, art. 12. Enquanto a meta Selic estiver acima de 8,5% ao ano, a poupança paga <b>0,5% ao mês mais a TR</b>. Com a Selic em 13,75% desde a última reunião do Copom (9 de dezembro de 2026), é essa regra que vale. 0,5% ao mês dá {n(poup_ano, 2)}% ao ano, antes da TR. Não tem imposto de renda para pessoa física.</p>
<p>O ponto fraco é o aniversário: o rendimento só cai na data de aniversário do depósito. Sacou um dia antes, perdeu o mês daquele dinheiro.</p>
<h3>Tesouro Selic e Tesouro Reserva</h3>
<p>O Tesouro Selic acompanha a taxa básica de juros. Segundo as regras do Tesouro Direto, quem pede o resgate em dia útil entre 9h30 e 13h recebe o dinheiro a partir das 13h do mesmo dia; depois das 13h, no dia útil seguinte. Há imposto de renda regressivo sobre o rendimento: 22,5% até 180 dias, 20% até 360, 17,5% até 720 e 15% depois disso. IOF só existe se o resgate for nos primeiros 30 dias.</p>
<p>A taxa de custódia da B3 é de 0,20% ao ano, mas no Tesouro Selic ela não é cobrada sobre até R$ 10.000 por CPF. Para quem está montando a primeira reserva, isso quer dizer custo zero de custódia.</p>
<p>O Tesouro Reserva é a versão feita para isso, oferecida pelo Banco do Brasil: rende pela Selic, aceita aplicações a partir de R$ 1 e funciona quase 24 horas por dia, sete dias por semana (fica fora do ar entre meia-noite e 1h). IR e IOF seguem as mesmas regras de renda fixa.</p>
<h3>CDB com liquidez diária e conta remunerada</h3>
<p>Muitos bancos e corretoras oferecem CDB que pode ser resgatado a qualquer dia, normalmente pagando um percentual do CDI. Para a reserva, procure 100% do CDI ou perto disso e liquidez diária de verdade, sem carência. O IR segue a mesma tabela regressiva.</p>
<h3>A garantia do FGC</h3>
<p>Conta corrente, poupança, CDB, RDB, LCI e LCA são cobertos pelo Fundo Garantidor de Créditos até <b>R$ 250 mil por CPF em cada instituição ou conglomerado</b>. Se mais de uma instituição quebrar em quatro anos, o total pago à mesma pessoa tem teto de R$ 1 milhão. Fundos de investimento não têm essa garantia. Quem tem reserva maior que R$ 250 mil pode dividir entre bancos de grupos diferentes.</p>
<p>Uma opinião franca: para a maioria das pessoas, metade no Tesouro Selic (ou Tesouro Reserva) e metade num CDB de liquidez diária no banco onde você já tem conta funciona bem. Uma parte cai na hora pelo Pix; a outra rende um pouco mais.</p>

<h2 id="seguro">Seguro-desemprego 2026: quanto ele cobre</h2>
<p>Para quem é CLT, o seguro-desemprego é um bom motivo para não precisar de 12 meses de reserva. Mas ele tem limite. O Ministério do Trabalho atualizou a tabela em janeiro de 2026. O cálculo usa o salário médio dos últimos meses antes da demissão:</p>
{table(['Salário médio', 'Como se calcula a parcela'], [
    ['Até R$ 2.222,17', 'Salário médio × 0,8'],
    ['De R$ 2.222,18 a R$ 3.703,99', 'O que passar de R$ 2.222,17 × 0,5, somado a R$ 1.777,74'],
    ['Acima de R$ 3.703,99', 'Valor fixo de R$ 2.518,65'],
])}
<p>A parcela nunca fica abaixo do salário mínimo, R$ 1.621,00. Veja o que isso dá em alguns salários, para 3 e para 5 parcelas:</p>
{table(['Salário médio', 'Parcela', '3 parcelas', '5 parcelas'], sal_rows)}
<p>O número de parcelas vem da Lei nº 7.998. Na primeira vez, quem trabalhou de 12 a 23 meses nos últimos 36 recebe 4 parcelas; com 24 meses ou mais, 5. Na segunda solicitação, 9 a 11 meses dão 3 parcelas. A partir da terceira, bastam 6 meses seguidos antes da dispensa para ter 3.</p>
<p>Quem ganhava R$ 5.000 e gasta R$ 4.000 recebe {brl(seguro(5000))} por mês de seguro. Faltam uns R$ 1.500 todo mês, e é isso que a reserva cobre enquanto você procura outro emprego.</p>

<h2 id="erros">Erros que fazem a reserva falhar</h2>
<p>O mais comum é misturar a reserva com a conta do dia a dia. Dinheiro que está à vista acaba indo para a viagem ou para a TV nova. Deixe numa conta ou aplicação separada, com nome, se o app permitir.</p>
<p>Outro erro é deixar tudo em algo que oscila. Ação, fundo multimercado, fundo imobiliário e cripto podem cair 20% no mês em que você é demitido. A reserva precisa estar lá inteira no dia ruim.</p>
<p>Também acontece de a meta ficar parada no tempo. Se o aluguel subiu, veio um filho ou você trocou de carro, a reserva de dois anos atrás pode não cobrir mais seis meses. Refaça a conta uma vez por ano.</p>
<p>E não confunda reserva de emergência com dinheiro para gastos previstos. IPVA, IPTU, material escolar e presente de Natal acontecem todo ano. Para eles, crie uma reserva separada. A de emergência é para o que você não consegue prever.</p>
<p>Usou a reserva? Tudo bem, é para isso que ela existe. O passo seguinte é voltar a pôr o valor de antes, antes de começar outros investimentos.</p>
<h2 id="faq" style="margin-top:22px">Perguntas frequentes</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Calculadora de reserva de emergência 2026 – meta e prazo'
DESC = ('Calcule sua reserva de emergência (3 a 12 meses de gastos) e o prazo para juntá-la. Com Selic 13,75%, regra da poupança, FGC e seguro-desemprego 2026.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Por', 'Hong Life Calculators'), ('Verificado em', CHK), ('Fontes', 'Planalto, Banco Central, Tesouro Direto, FGC, MTE')],
            [('form', 'Calculadora'), ('conta', 'Como a conta é feita'), ('meses', '3, 6 ou 12 meses?'), ('exemplos', 'Exemplos'),
             ('onde', 'Onde guardar'), ('seguro', 'Seguro-desemprego 2026'), ('erros', 'Erros comuns'), ('faq', 'Perguntas frequentes')],
            'Nesta página', views=('#ex-table', 'pt'))
    print(out)
