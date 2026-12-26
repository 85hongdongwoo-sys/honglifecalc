"""/br/calculadora-juros-compostos.html (2026-12-15) — português (Brasil), juros compostos com aportes mensais.

Calculadora (IDs P, m, r, y mantidos; novo: rt = tipo de taxa):
- O original sempre usava taxa anual NOMINAL (r/12). No Brasil, taxa "ao ano" de CDB, Tesouro, Selic e CET é EFETIVA,
  então 12% a.a. virava 1,000% a.m. em vez de 0,949% a.m. (R$ 434.564 em vez de R$ 414.945 no exemplo padrão).
  Agora: rt = ef (padrão, i = (1+a)^(1/12)-1), nom (a/12) ou am (taxa já mensal). Mesmo padrão de /br/financiamento-sac-price.html.
- Mostra também taxa mensal/anual equivalente, IR estimado pela tabela regressiva (cada aporte com o seu prazo) e valor líquido.
- Aporte no fim de cada mês (igual ao original). Prazo em dias = meses × 365,25/12.
- Mesma fórmula nominal (r/1200) existe em /br/calculadora-aposentadoria.html e /br/calculadora-meta-de-economia.html (fora do escopo).

Fontes oficiais, verificadas em 15/12/2026:
- Receita Federal, "Tributação de 2026": renda fixa em geral 22,5% até 180 dias, 20% de 181 a 360, 17,5% de 361 a 720, 15% acima de 720.
  https://www.gov.br/receitafederal/pt-br/assuntos/meu-imposto-de-renda/tabelas/2026
- Decreto 6.306/2007 art. 32 + Anexo: IOF 1% ao dia limitado a % do rendimento (96% no dia 1, 50% no 15, 33% no 20, 0 no 30).
  https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2007/decreto/d6306.htm
- Portal do Investidor (gov.br/investidor), Títulos bancários: poupança 0,5% a.m. + TR com Selic acima de 8,5% a.a., isenta de IR;
  LCI/LCA isentas de IR para pessoa física; FGC R$ 250 mil por CPF e por instituição, teto global R$ 1 milhão a cada 4 anos.
  https://www.gov.br/investidor/pt-br/investir/tipos-de-investimentos/titulos-bancarios
- Banco Central, comunicado do Copom: Selic mantida em 13,75% a.a. https://www.bcb.gov.br/en/pressdetail/2695/nota
  Data (9/12/2026) e unanimidade: Agência Brasil (EBC)
  https://agenciabrasil.ebc.com.br/economia/noticia/2026-12/copom-mantem-juros-basicos-em-1375-ao-ano-por-segunda-vez-seguida
- IBGE, 11/12/2026: IPCA novembro 2026 0,36%; no ano 4,47%; 12 meses 4,82%.
  https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/49019-ipca-fica-em-0-36-em-novembro
Não usado (não verificado hoje em fonte oficial): valor da TR, taxa CDI, taxas médias de cartão/cheque especial, tabela IOF dia a dia completa.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/br/calculadora-juros-compostos.html'
CHK = '15 de dezembro de 2026'


def mi(r, t='ef'): return r if t == 'am' else (r / 12 if t == 'nom' else (1 + r) ** (1 / 12) - 1)
def al(d): return .225 if d <= 180 else .2 if d <= 360 else .175 if d <= 720 else .15


def sim(P0, m, r, y, t='ef'):
    i = mi(r, t); n = round(y * 12); g = (1 + i) ** n
    fv = P0 * g + (m * (g - 1) / i if i else m * n); dep = P0 + m * n
    ir = P0 * (g - 1) * al(n * 365.25 / 12)
    for j in range(1, n + 1):
        k = n - j; ir += m * ((1 + i) ** k - 1) * al(k * 365.25 / 12)
    return fv, dep, fv - dep, ir


def R(x, d=None):
    if d is None: d = 2 if abs(x) < 100 else 0
    s = f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return 'R$ ' + s


def pc(x, d=2): return f'{x * 100:.{d}f}'.replace('.', ',') + '%'


form = ('<form class="card" id="form" onsubmit="return false"><h2>Seus dados</h2>'
        '<label class="f"><span>Valor inicial (R$)</span><input id="P" inputmode="decimal" value="55.000"></label>'
        '<label class="f"><span>Aporte mensal (R$)</span><input id="m" inputmode="decimal" value="1.100"></label>'
        '<label class="f"><span>Taxa de juros (%)</span><input id="r" inputmode="decimal" value="12"></label>'
        '<label class="f"><span>Tipo de taxa</span><select id="rt"><option value="ef" selected>Ao ano (efetiva)</option>'
        '<option value="nom">Ao ano nominal (÷ 12)</option><option value="am">Ao mês</option></select>'
        '<small>CDB, Tesouro e Selic são informados ao ano, taxa efetiva.</small></label>'
        '<label class="f"><span>Prazo (anos)</span><input id="y" inputmode="decimal" value="10"></label></form>')

calc = r'''function calc(){const P=num('P'),m=num('m'),r=num('r')/100,t=($('rt')||{}).value||'ef',i=t==='am'?r:t==='nom'?r/12:Math.pow(1+r,1/12)-1,n=Math.max(0,Math.round(num('y')*12)),g=Math.pow(1+i,n),fv=P*g+(i?m*(g-1)/i:m*n),dep=P+m*n;
 const al=d=>d<=180?.225:d<=360?.2:d<=720?.175:.15,D=365.25/12;let ir=P*(g-1)*al(n*D);for(let j=1;j<=n;j++){const k=n-j;ir+=m*(Math.pow(1+i,k)-1)*al(k*D)}ir=Math.max(0,ir);
 const yrs=Math.floor(n/12);let rows=[];for(let y=1;y<=yrs;y++){const gg=Math.pow(1+i,y*12),v=P*gg+(i?m*(gg-1)/i:m*y*12),dd=P+m*y*12;if(y%Math.max(1,Math.round(yrs/10))===0||y===yrs)rows.push([y,mf(v),mf(dd),mf(v-dd)])}
 return big(O.fv,mf(fv),O.int+': '+mf(fv-dep))+kv([[O.dep,mf(dep)],[O.int,mf(fv-dep),'pos'],['Taxa mensal equivalente',nn(i*100,3)+'%'],['Taxa anual efetiva',nn((Math.pow(1+i,12)-1)*100,2)+'%'],['IR estimado (CDB/Tesouro)',mf(ir)],['Valor líquido após IR',mf(fv-ir),'pos']])+(rows.length?tb([O.yr,O.fv,O.dep,'Juros acumulados'],rows):'')}'''

d = sim(55000, 1100, .12, 10)
dn = sim(55000, 1100, .12, 10, 'nom')
a1 = sim(10000, 0, .1375, 1)
a2 = sim(10000, 0, .1375, 2)
a05 = sim(10000, 0, .1375, 0.5)
p30 = sim(0, 500, .10, 30); p20 = sim(0, 500, .10, 20); p10 = sim(0, 500, .10, 10)
pou = sim(10000, 0, .005, 10, 'am')
selic10 = sim(10000, 0, .1375, 10)
m1000 = sim(0, 1000, .12, 5)
div = sim(5000, 0, .03, 1, 'am')
nom1 = sim(1000, 0, .12, 1, 'nom')
lci = sim(10000, 0, .11, 2)
real = 1.12 / 1.0482 - 1
RAT = f'{p20[0] / p10[0]:.1f}'.replace('.', ',')
for x in (d, dn, a1, a2, a05, p30, p20, p10, pou, selic10, m1000, div, nom1, lci):
    print([round(v, 2) for v in x])
print('real', real, 'poup aa', 1.005 ** 12 - 1, 'i12', mi(.12))

ex = [
    ['Exemplo padrão da calculadora', 'R$ 55.000 + R$ 1.100/mês', '12% a.a.', '10 anos', R(d[1]), R(d[0]), R(d[0] - d[3])],
    ['R$ 500 por mês, começando do zero', 'R$ 500/mês', '10% a.a.', '30 anos', R(p30[1]), R(p30[0]), R(p30[0] - p30[3])],
    ['O mesmo, por 20 anos', 'R$ 500/mês', '10% a.a.', '20 anos', R(p20[1]), R(p20[0]), R(p20[0] - p20[3])],
    ['O mesmo, por 10 anos', 'R$ 500/mês', '10% a.a.', '10 anos', R(p10[1]), R(p10[0]), R(p10[0] - p10[3])],
    ['R$ 10 mil parados à taxa da Selic', 'R$ 10.000', '13,75% a.a.', '2 anos', R(a2[1]), R(a2[0]), R(a2[0] - a2[3])],
    ['R$ 1.000 por mês', 'R$ 1.000/mês', '12% a.a.', '5 anos', R(m1000[1]), R(m1000[0]), R(m1000[0] - m1000[3])],
]

irtab = table(['Prazo da aplicação', 'Alíquota de IR', 'Em R$ 1.000 de rendimento'],
              [['até 180 dias', '22,5%', 'R$ 225'], ['de 181 a 360 dias', '20%', 'R$ 200'],
               ['de 361 a 720 dias', '17,5%', 'R$ 175'], ['acima de 720 dias', '15%', 'R$ 150']])

iof = table(['Dia do resgate', 'IOF leva do rendimento'], [['1º dia', '96%'], ['5º dia', '83%'], ['10º dia', '66%'],
                                                         ['15º dia', '50%'], ['20º dia', '33%'], ['25º dia', '16%'], ['29º dia', '3%'], ['30º dia em diante', 'zero']])

conv = table(['Taxa ao ano (efetiva)', 'Taxa ao mês equivalente', 'Se alguém dividir por 12'],
             [[pc(a, 2 if a * 100 % 1 else 0), pc(mi(a), 3), pc(a / 12, 3)] for a in (.06, .10, .12, .1375, .15)])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       f'Juros compostos são juros sobre juros: cada mês o rendimento entra no saldo e passa a render também. '
       f'R$ 55.000 iniciais mais R$ 1.100 por mês, a 12% ao ano (taxa efetiva, equivalente a 0,949% ao mês), viram <b>{R(d[0])}</b> em 10 anos, '
       f'antes do IR. Em CDB e Tesouro, o imposto segue a tabela regressiva de 2026: 22,5% até 180 dias e 15% acima de 720 dias.</p>')

FAQ = [
    ('Como calcular juros compostos?',
     f'A fórmula é Montante = Capital × (1 + i)<sup>n</sup>, com i a taxa do período e n o número de períodos. R$ 10.000 a 13,75% ao ano por 2 anos: 10.000 × 1,1375² = {R(a2[0])}. '
     'Se houver aportes mensais, cada aporte rende pelo tempo que fica aplicado; a calculadora soma tudo isso para você.'),
    ('Quanto rende R$ 10 mil em um ano?',
     f'Depende da taxa. A 13,75% ao ano, que é a Selic atual, seriam {R(a1[0])} brutos, ou seja, R$ 1.375 de juros. Em um CDB com esse rendimento, o IR de 17,5% (um ano tem 365 dias, faixa de 361 a 720 dias) leva {R(a1[3])}. '
     f'Na poupança, a 0,5% ao mês sem contar a TR, o mesmo valor viraria {R(10000 * 1.005 ** 12)}, sem IR.'),
    ('Taxa de 1% ao mês é igual a 12% ao ano?',
     'Não. Com juros compostos, 1% ao mês dá 12,68% ao ano, porque o juro de cada mês também rende. No caminho inverso, 12% ao ano efetivos correspondem a 0,949% ao mês. '
     'É por isso que a calculadora pergunta o tipo de taxa.'),
    ('Quanto preciso investir por mês para chegar a R$ 1 milhão?',
     f'Com R$ 500 por mês a 10% ao ano efetivos, o saldo bruto passa de R$ 1 milhão em 30 anos ({R(p30[0])}). Desse total, só {R(p30[1])} saíram do seu bolso. '
     'Com prazo menor, o aporte precisa ser bem maior: teste valores na calculadora.'),
    ('A poupança rende juros compostos?',
     'Sim. Pelo Portal do Investidor, com a Selic acima de 8,5% ao ano a poupança rende 0,5% ao mês mais a TR, e o rendimento de cada mês se soma ao saldo. '
     'Para a calculadora, escolha "Ao mês" e digite 0,5; a TR fica de fora, então o resultado real pode ser um pouco maior.'),
    ('Como o imposto de renda afeta os juros compostos?',
     f'Em CDB, Tesouro Direto e fundos de renda fixa, o IR é cobrado só no resgate (ou no come-cotas, nos fundos), sobre o rendimento. A alíquota cai com o tempo: 22,5%, 20%, 17,5% e 15% acima de 720 dias. '
     f'No exemplo padrão, o IR estimado é de {R(d[3])}, e o líquido fica em {R(d[0] - d[3])}.'),
    ('O que é IOF e quando ele aparece?',
     'Se você resgata uma aplicação de renda fixa antes de 30 dias, o IOF fica com parte do rendimento: 96% no primeiro dia, 50% no 15º, zero a partir do 30º. '
     'A regra está no art. 32 do Decreto 6.306/2007. Para quem deixa o dinheiro aplicado por meses, ele não pesa.'),
    ('Qual a diferença entre juros simples e compostos?',
     f'Nos simples, o juro é calculado sempre sobre o valor inicial. R$ 10.000 a 13,75% por 10 anos dariam R$ 23.750. Nos compostos, o juro rende junto: {R(selic10[0])}. '
     'No começo a diferença é pequena; com o passar dos anos ela vira a maior parte do saldo.'),
    ('Qual a taxa de juros real do meu investimento?',
     f'É o que sobra depois da inflação: (1 + taxa) ÷ (1 + inflação) − 1. Com 12% ao ano e o IPCA de 4,82% em 12 meses até novembro de 2026 (IBGE), o ganho real é de cerca de {pc(real)} ao ano, antes do IR.'),
    ('Juros compostos também valem para dívidas?',
     f'Valem, e é aí que eles assustam. Uma dívida de R$ 5.000 a 3% ao mês, sem nenhum pagamento, chega a {R(div[0])} em 12 meses. '
     'Se você tem dívida cara e dinheiro aplicado ao mesmo tempo, quitar a dívida costuma ser o "investimento" que mais rende.'),
]

SRC = (f'<p class="note">Fontes (consultadas em {CHK}): '
       '<a href="https://www.gov.br/receitafederal/pt-br/assuntos/meu-imposto-de-renda/tabelas/2026" rel="nofollow">Receita Federal – Tributação de 2026</a>; '
       '<a href="https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2007/decreto/d6306.htm" rel="nofollow">Decreto nº 6.306/2007 (IOF), art. 32 e Anexo</a>; '
       '<a href="https://www.gov.br/investidor/pt-br/investir/tipos-de-investimentos/titulos-bancarios" rel="nofollow">Portal do Investidor – Títulos bancários</a>; '
       '<a href="https://www.bcb.gov.br/en/pressdetail/2695/nota" rel="nofollow">Banco Central – comunicado do Copom (Selic 13,75% a.a.)</a>; '
       '<a href="https://agenciabrasil.ebc.com.br/economia/noticia/2026-12/copom-mantem-juros-basicos-em-1375-ao-ano-por-segunda-vez-seguida" rel="nofollow">Agência Brasil – decisão de 9/12/2026</a>; '
       '<a href="https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/49019-ipca-fica-em-0-36-em-novembro" rel="nofollow">IBGE – IPCA de novembro de 2026</a>. '
       'Todos os exemplos foram calculados com a fórmula desta calculadora. As taxas dos exemplos são ilustrativas, não ofertas de nenhuma instituição. Simulação, não recomendação de investimento.</p>')

ART = BOX + f'''<h2 id="como">Como a calculadora faz a conta</h2>
<p>Todo mês acontecem duas coisas. O saldo ganha os juros do mês, e depois entra o seu aporte. No mês seguinte, os juros são calculados sobre esse saldo maior. Esse "juro sobre juro" é o que o povo chama de efeito bola de neve.</p>
<p>Com os valores que já vêm preenchidos: você começa com R$ 55.000, coloca R$ 1.100 todo mês e a aplicação rende 12% ao ano. Em 10 anos, saíram do seu bolso {R(d[1])}. O saldo final é de <b>{R(d[0])}</b>. A diferença, {R(d[2])}, são juros.</p>
<p>Para quem gosta da fórmula: o valor inicial cresce como Capital × (1 + i)<sup>n</sup>. Os aportes somam Aporte × [(1 + i)<sup>n</sup> − 1] ÷ i. Aqui i é a taxa ao mês e n o número de meses. A calculadora considera que o aporte entra no fim de cada mês, como acontece com quem investe depois de receber o salário.</p>

<h2 id="taxa">Taxa ao ano, ao mês e a pegadinha do "dividir por 12"</h2>
<p>No Brasil, quando o banco, a corretora ou o Tesouro Direto falam em "12% ao ano", quase sempre é taxa <b>efetiva</b>. Quer dizer: em 12 meses, o dinheiro cresce exatamente 12%. A taxa mensal que leva a isso não é 1%, é 0,949%.</p>
<p>Até esta revisão, esta calculadora dividia a taxa anual por 12. Parece inofensivo, mas no exemplo padrão o resultado ficava em R$ 434.564, quase R$ 20 mil a mais do que o correto ({R(d[0])}). Agora você escolhe o tipo de taxa. Deixe em "Ao ano (efetiva)" para CDB, LCI, LCA, Tesouro e Selic. Use "Ao mês" para poupança e para dívidas, que costumam vir em % ao mês.</p>
{conv}
<p>A coluna da direita mostra o erro de quem divide por 12. Ele parece pequeno, uma diferença na terceira casa decimal, mas juros compostos multiplicam pequenas diferenças. Em 30 anos, o estrago fica grande.</p>

<h2 id="exemplos">Exemplos com números redondos</h2>
<p>Todas as linhas foram calculadas com a fórmula desta página, com taxa efetiva ao ano e aporte no fim do mês. O valor líquido usa a tabela regressiva do IR, contando o prazo de cada aporte separadamente.</p>
<div id="ex-table">{table(['Situação', 'Quanto entra', 'Taxa', 'Prazo', 'Total investido', 'Saldo bruto', 'Líquido após IR'], ex)}</div>
<p>As três linhas de R$ 500 por mês contam a história toda. Em 10 anos, o saldo é de {R(p10[0])}. Dobrando o prazo para 20 anos, você investe o dobro, mas o saldo fica {RAT} vezes maior. Em 30 anos, passa de R$ 1 milhão com só {R(p30[1])} saídos do seu bolso. O tempo pesa mais do que o tamanho do aporte.</p>
<p>A linha dos R$ 10 mil parados mostra o outro lado. Em dois anos, a 13,75% ao ano, eles viram {R(a2[0])}. Bom, mas sem aporte a bola de neve cresce devagar no começo.</p>

<h2 id="selic">Selic, inflação e o que é uma taxa "boa" hoje</h2>
<p>A Selic é a taxa básica de juros do país, definida pelo Copom do Banco Central. Na reunião de 9 de dezembro de 2026, ela foi mantida em <b>13,75% ao ano</b>, segundo o comunicado do Banco Central. Ela serve de régua: o Tesouro Selic acompanha essa taxa, e muitos CDBs pagam um percentual do CDI, que anda colado nela.</p>
<p>Mas rendimento bruto não é ganho de verdade. O IBGE informou em 11 de dezembro que o IPCA acumulou 4,82% nos 12 meses até novembro de 2026. Uma aplicação de 12% ao ano, descontada essa inflação, dá um ganho real de cerca de {pc(real)} ao ano, e isso antes do imposto. Quer saber se a sua aplicação está ganhando da inflação? Compare sempre com o IPCA, não com zero.</p>
<p>Uma dica honesta: para simular décadas, não use a Selic de hoje como se fosse durar para sempre. Ela sobe e desce. Uma taxa um pouco mais conservadora no simulador evita frustração.</p>

<h2 id="ir">Imposto de renda: a tabela regressiva</h2>
<p>Em CDB, Tesouro Direto, debêntures comuns e fundos de renda fixa de longo prazo, o imposto incide só sobre o rendimento, e a alíquota diminui quanto mais tempo o dinheiro fica aplicado. A Receita Federal publica a tabela de 2026 assim:</p>
{irtab}
<p>Repare que o IR não é cobrado todo ano sobre CDB e Tesouro: ele sai no resgate. Isso ajuda os juros compostos, porque o valor que seria imposto continua rendendo até lá. Nos fundos, existe o come-cotas, que antecipa parte do IR duas vezes por ano.</p>
<p>Quando há aportes mensais, cada aporte tem a sua própria data. O dinheiro que entrou no primeiro mês vai pagar 15%, mas o que entrou no último mês ainda está na faixa de 22,5%. A calculadora faz essa conta aporte por aporte para chegar ao "IR estimado". É uma estimativa: corretoras resgatam por ordem de aplicação e podem arredondar dias de outra forma.</p>
<p>Poupança, LCI e LCA são isentas de IR para pessoa física, segundo o Portal do Investidor. Por isso uma LCI de 11% ao ano pode render líquido mais do que um CDB de 12%. Em 2 anos, R$ 10 mil numa LCI de 11% chegam a {R(lci[0])} sem IR. Num CDB de 12%, o bruto é {R(sim(10000, 0, .12, 2)[0])} e, tirando 15%, sobra {R(sim(10000, 0, .12, 2)[0] - sim(10000, 0, .12, 2)[3])}.</p>

<h2 id="iof">IOF: só para quem resgata antes de 30 dias</h2>
<p>O IOF sobre aplicações tem uma tabela própria, do art. 32 do Decreto 6.306/2007. A alíquota é de 1% ao dia, mas limitada a um percentual do rendimento que cai dia a dia, até zerar no 30º dia.</p>
{iof}
<p>Na prática: se você pode precisar do dinheiro em poucos dias, o rendimento de uma aplicação nova vai quase todo embora. Para reserva de emergência, isso conta. Para quem investe pensando em anos, o IOF não muda nada no resultado da calculadora.</p>

<h2 id="poupanca">Poupança na calculadora</h2>
<p>A regra da poupança, segundo o Portal do Investidor: enquanto a Selic estiver acima de 8,5% ao ano, ela rende 0,5% ao mês mais a TR. Com a Selic em 13,75%, é essa regra que vale hoje. Para simular, escolha "Ao mês" e digite 0,5.</p>
<p>Sem contar a TR, 0,5% ao mês dá {pc(1.005 ** 12 - 1)} ao ano. R$ 10 mil ficam em {R(pou[0])} depois de 10 anos. A mesma quantia a 13,75% ao ano bruto chegaria a {R(selic10[0])}; mesmo tirando 15% de IR sobre o rendimento, sobram {R(selic10[0] - selic10[3])}. A isenção da poupança não compensa uma diferença de taxa desse tamanho.</p>
<p>A poupança ainda tem o seu lugar: é simples, tem liquidez imediata e conta com o FGC. Mas o "aniversário" conta. Quem tira antes do dia do aniversário mensal perde o rendimento daquele mês.</p>

<h2 id="divida">Juros compostos contra você</h2>
<p>A mesma conta que faz o investimento crescer faz a dívida explodir. Cartão de crédito rotativo, cheque especial e empréstimo pessoal costumam ser informados em % ao mês, e o número parece pequeno. Uma dívida de R$ 5.000 a 3% ao mês, sem pagamento nenhum, vira {R(div[0])} em um ano. Em taxa anual, 3% ao mês são {pc(1.03 ** 12 - 1, 1)}.</p>
<p>Se você tem dinheiro aplicado e dívida cara ao mesmo tempo, faça a comparação com as duas taxas na mesma unidade. Quase sempre quitar a dívida ganha de qualquer aplicação.</p>

<h2 id="garantia">Segurança: FGC e limites</h2>
<p>CDB, LCI, LCA e poupança contam com o Fundo Garantidor de Créditos. Pelo Portal do Investidor, a garantia é de até R$ 250 mil por CPF e por instituição financeira, com um teto global de R$ 1 milhão a cada quatro anos. Os juros entram nessa conta. Se a sua simulação passa de R$ 250 mil em um só banco, pode valer a pena dividir entre instituições.</p>
<p>O Tesouro Direto não tem FGC: o risco é o do governo federal.</p>

<h2 id="erros">Erros comuns em simulações</h2>
<p>Usar taxa ao mês com o seletor em "ao ano", ou o contrário. O resultado fica absurdo e ninguém percebe. Confira a linha "Taxa anual efetiva" no resultado: ela precisa bater com o que a instituição anunciou.</p>
<p>Esquecer a inflação. R$ 1 milhão daqui a 30 anos não compra o que R$ 1 milhão compra hoje. Para pensar em poder de compra, simule com a taxa real (taxa menos inflação) no lugar da taxa nominal.</p>
<p>Comparar bruto com líquido. Um CDB e uma LCI só se comparam depois do IR. Use a linha "Valor líquido após IR" da calculadora, e lembre que para LCI, LCA e poupança o líquido é o próprio saldo.</p>
<p>Achar que o aporte fixo vai durar décadas. Na vida real, o aporte costuma subir com o salário. Se você conseguir reajustar o aporte todo ano, o resultado final tende a ser maior do que o desta simulação.</p>
<h2 id="faq" style="margin-top:22px">Perguntas frequentes sobre juros compostos</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Calculadora de juros compostos 2026 – com aportes, IR e taxa efetiva'
DESC = ('Simule juros compostos com aportes mensais e taxa ao ano ou ao mês: saldo final, juros, IR pela tabela regressiva e valor líquido. '
        'Selic 13,75% (dez/2026).')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Por', 'Hong Life Calculators'), ('Verificado em', CHK), ('Fontes', 'Receita Federal, Banco Central, IBGE, Portal do Investidor, Planalto')],
            [('form', 'Calculadora'), ('como', 'Como a conta é feita'), ('taxa', 'Taxa ao ano x ao mês'), ('exemplos', 'Exemplos'),
             ('selic', 'Selic e inflação'), ('ir', 'Imposto de renda'), ('iof', 'IOF'), ('poupanca', 'Poupança'),
             ('divida', 'Juros nas dívidas'), ('garantia', 'FGC'), ('erros', 'Erros comuns'), ('faq', 'Perguntas frequentes')],
            'Nesta página', views=('#ex-table', 'pt'))
    print(out)
