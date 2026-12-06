"""/pt/calculadora-inflacao.html — Portugal (pt-PT), enriched 2026-12-06.
Official figures checked 6 Dec 2026:
- IPC Portugal out/2026: homóloga 3,8 %, mensal 0,2 %, média 12 meses 2,9 % (INE, via SREA Açores destaque 11/11/2026; BPstat 'Inflação em Portugal')
- IPC 2025 média anual 2,34 % (INE, via SREA Açores IPC dezembro 2025)
- BCE: objetivo simétrico de 2 % a médio prazo (comunicado BCE 30/06/2025)
- Projeções BCE set/2026 (área do euro, IHPC): 2026 3,0 %, 2027 2,5 %, 2028 2,1 %
- Coeficiente de atualização de rendas: 2025 1,0216; 2026 1,0224; 2027 1,0256 (Portal da Habitação / Aviso n.º 24199/2026/2)
Left out (could not open the official page today): INE flash estimate for Nov 2026, Banco de Portugal Oct 2026 projections.
Examples computed with the page's own formula: futuro = valor × (1 + i)^anos ; valor real = valor ÷ (1 + i)^anos."""
import sys, re, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/pt/calculadora-inflacao.html'
CHK = '6 de dezembro de 2026'

# calc: same formula; cents shown below 10 000 € (mf2) and a year-by-year table
calc = '''function calc(){const A=num('A'),i=num('r')/100,y=num('y'),g=Math.pow(1+i,y);
  const rows=[];if(y>0&&y<=100){const st=y>12?Math.ceil(y/10):1;for(let k=st;k<y;k+=st){const h=Math.pow(1+i,k);rows.push([k,mf2(A*h),mf2(A/h)])}const yy=Number.isInteger(y)?y:nn(y,1);rows.push([yy,mf2(A*g),mf2(A/g)])}
  return big(O.fut,mf2(A*g),O.cum+': '+pc(g-1,1))+kv([[O.pp,mf2(A/g)],['Diferença em euros',mf2(A*g-A)]])+(rows.length?tb([O.yr,O.fut,'Valor real de '+mf2(A)],rows):'')}'''


def e(x):
    """pt-PT money like the calculator's mf2: cents below 10 000 €, thin space thousands."""
    d = 2 if abs(x) < 10000 else 0
    s = f"{x:,.{d}f}".replace(',', ' ').replace('.', ',')
    return s + ' €'


def pc(x):
    return f"{x*100:.1f}".replace('.', ',') + ' %'


EXR = []
for lab, A, r, y in [('Despesa de 900 € com a inflação de 2025 (2,3 %), daqui a 10 anos', 900, 2.3, 10),
                     ('1 000 € com a inflação de outubro de 2026 (3,8 %), daqui a 1 ano', 1000, 3.8, 1),
                     ('1 000 € com a meta do BCE (2 %), daqui a 20 anos', 1000, 2, 20),
                     ('Poupança de 10 000 € parada a 2,3 %, durante 5 anos', 10000, 2.3, 5),
                     ('Renda de 800 € atualizada em 2,56 % (coeficiente de 2027)', 800, 2.56, 1)]:
    g = (1 + r / 100) ** y
    EXR.append([lab, f"{str(r).replace('.', ',')} % × {y} {'ano' if y == 1 else 'anos'}", e(A * g), e(A / g), pc(g - 1)])
for x in EXR: print(x)
dbl = 70 / 2.3, math.log(2) / math.log(1.023)
print('double', dbl)

FAQ = [
    ("Qual é a taxa de inflação em Portugal?", "Em outubro de 2026 os preços no consumidor (IPC) estavam <b>3,8 %</b> acima de outubro de 2025, segundo o INE. A média dos últimos 12 meses era <b>2,9 %</b>. Em 2025, a inflação média anual foi <b>2,3 %</b>."),
    ("Como se calcula o valor de um preço no futuro com a inflação?", "Multiplique o preço por (1 + inflação) uma vez por cada ano. Exemplo: 900 € com 2,3 % ao ano durante 10 anos = 900 × 1,023¹⁰ = <b>1 129,79 €</b>. A subida total é 25,5 %, mais do que 10 × 2,3 % = 23 %, porque cada ano a subida conta sobre o preço já mais alto."),
    ("Quanto valem 1 000 € daqui a 10 anos?", "Depende da inflação. Com 2 % ao ano (a meta do BCE), 1 000 € de hoje compram o mesmo que cerca de 820 € hoje: 1 000 ÷ 1,02¹⁰ = <b>820,35 €</b>. Com 3,8 % ao ano, ficam só <b>688,69 €</b>."),
    ("O que é a taxa de variação homóloga e a média dos últimos 12 meses?", "A <b>homóloga</b> compara um mês com o mesmo mês do ano anterior (outubro de 2026 contra outubro de 2025: 3,8 %). A <b>média dos últimos 12 meses</b> faz a média de um ano inteiro e muda devagar (2,9 % em outubro de 2026). Para contas de longo prazo, a média anual é a mais útil."),
    ("Quanto vão subir as rendas em 2027?", "O coeficiente de atualização das rendas para 2027 é <b>1,0256</b>, ou seja, até <b>+2,56 %</b>. Uma renda de 800 € pode passar a 820,48 €. Em 2026 o coeficiente foi 1,0224 e em 2025 foi 1,0216."),
    ("Qual é a meta de inflação do Banco Central Europeu?", "O BCE quer uma inflação de <b>2 %</b> a médio prazo, e trata desvios para cima e para baixo como igualmente indesejáveis (meta simétrica). Nas projeções de setembro de 2026, o BCE previa para a área do euro 3,0 % em 2026, 2,5 % em 2027 e 2,1 % em 2028."),
    ("Em quantos anos os preços duplicam?", "Divida 70 pela inflação anual (a «regra do 70»). Com 2,3 % ao ano, os preços duplicam em cerca de <b>30 anos</b> (70 ÷ 2,3 ≈ 30). Com 3,5 %, bastam cerca de 20 anos."),
]
print(1000 / 1.02 ** 10, 1000 / 1.038 ** 10)

art = '''<h2 id="exemplos">Exemplos com números reais</h2>
<div id="examples">''' + table(['Situação', 'Inflação × tempo', 'Preço no futuro', 'Valor real do dinheiro de hoje', 'Subida total'], EXR) + '''</div>
<p class="note">Calculado com a fórmula desta calculadora. «Valor real» = quanto vale o dinheiro de hoje, em poder de compra, no fim do período.</p>
<h2 id="numeros">Inflação em Portugal: os números oficiais</h2>
<p><b>Inflação</b> é a subida geral dos preços. O INE mede-a com o <b>IPC</b> (Índice de Preços no Consumidor): o preço de um «cabaz» de compras típicas das famílias, mês a mês.</p>
''' + table(['Indicador', 'Valor', 'O que quer dizer'], [
    ['IPC – taxa homóloga, outubro de 2026', '3,8 %', 'Os preços estavam 3,8 % acima de outubro de 2025'],
    ['IPC – variação mensal, outubro de 2026', '0,2 %', 'Subida face a setembro de 2026'],
    ['IPC – média dos últimos 12 meses, outubro de 2026', '2,9 %', 'Média de novembro de 2025 a outubro de 2026'],
    ['IPC – média anual de 2025', '2,3 %', 'Inflação do ano 2025 completo'],
    ['Meta do BCE', '2 %', 'Objetivo de inflação a médio prazo para a área do euro'],
    ['Projeção do BCE para a área do euro (set. 2026)', '3,0 % (2026) · 2,5 % (2027) · 2,1 % (2028)', 'Previsão, não um valor medido'],
    ['Coeficiente de atualização de rendas 2027', '1,0256', 'As rendas podem subir até 2,56 %'],
]) + '''
<p class="note">Fontes oficiais na lista no fim da página, consultadas a ''' + CHK + '''.</p>
<h2 id="como">Como funciona a conta</h2>
<p><b>Primeiro um exemplo:</b> uma despesa de 900 € e inflação de 2,3 % ao ano. Ao fim de 1 ano custa 900 × 1,023 = 920,70 €. No 2.º ano a subida de 2,3 % é aplicada a 920,70 €, e assim por diante. Ao fim de 10 anos custa <b>1 129,79 €</b>.</p>
<ul><li><b>Preço no futuro</b> = valor de hoje × (1 + inflação)<sup>anos</sup>.</li>
<li><b>Valor real do dinheiro de hoje</b> = valor ÷ (1 + inflação)<sup>anos</sup>. Com os mesmos números: 900 ÷ 1,023¹⁰ = 716,95 €. Ou seja, 900 € guardados debaixo do colchão compram daqui a 10 anos o que hoje custa cerca de 717 €.</li>
<li><b>Subida total</b> = (1 + inflação)<sup>anos</sup> − 1. Por isso 10 anos a 2,3 % dão 25,5 % e não 23 %: é o efeito dos <b>juros compostos</b> (a subida de cada ano soma-se à dos anos anteriores).</li></ul>
<p>A tabela por anos, por baixo do resultado, mostra o caminho ano a ano. Pode trocar entre tabela e gráfico.</p>
<h2 id="dicas">Dicas e erros comuns</h2>
<ul><li><b>Escolha a taxa certa.</b> Para o passado, use a inflação real do INE. Para o futuro ninguém sabe ao certo: experimente 2 % (meta do BCE) e um valor mais alto, como 3,8 %, para ver a diferença.</li>
<li><b>Não some as taxas.</b> 3 anos a 3,8 % não são 11,4 %, são 11,8 % (100 € passam a 111,84 €).</li>
<li><b>Poupança parada perde valor.</b> Se o depósito rende menos do que a inflação, o dinheiro compra cada vez menos. Compare a taxa de juro líquida de impostos com a inflação.</li>
<li><b>Homóloga ≠ média anual.</b> A taxa homóloga de um mês pode subir ou descer muito; para contas de vários anos use a média anual.</li>
<li><b>Os seus preços podem subir mais ou menos.</b> O IPC é a média de um cabaz típico. Se gasta muito em renda ou alimentação, a sua «inflação pessoal» pode ser diferente.</li>
<li><b>Escreva decimais com vírgula</b> (2,3) e valores sem ponto de milhares (10000).</li></ul>
<h2 id="faq" style="margin-top:22px">Perguntas frequentes</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + '''
<p class="note">Fontes (consultadas a ''' + CHK + '''): INE – IPC de outubro de 2026 (taxa homóloga, mensal e média de 12 meses), divulgado pelo <a href="https://srea.azores.gov.pt/2026/11/11/ipc-outubro-2026/" rel="nofollow">Serviço Regional de Estatística dos Açores</a> e pelo <a href="https://bpstat.bportugal.pt/conteudos/noticias/1299" rel="nofollow">BPstat – Banco de Portugal</a>; INE – média anual de 2025 (<a href="https://srea.azores.gov.pt/wp-content/uploads/2026/01/122025Pub_IPC.pdf" rel="nofollow">SREA, IPC dezembro 2025</a>); <a href="https://www.ecb.europa.eu/press/pr/date/2025/html/ecb.pr250630~aabf988af8.pt.html" rel="nofollow">BCE – estratégia de política monetária (meta de 2 %)</a>; <a href="https://www.ecb.europa.eu/press/projections/html/ecb.projections202609_ecbstaff~8e340fc69d.pt.html" rel="nofollow">BCE – projeções de setembro de 2026</a>; <a href="https://portaldahabitacao.pt/coeficientes-de-atualizacao-de-rendas" rel="nofollow">Portal da Habitação – coeficientes de atualização de rendas</a>. Exemplos calculados com esta calculadora.</p>'''

out = build(P, 'Calculadora de inflação 2026 – Portugal: preço futuro e poder de compra',
            'Quanto vale o seu dinheiro com a inflação? Preço futuro, valor real e subida total. IPC de outubro de 2026: 3,8 %; média de 2025: 2,3 %. Com exemplos e rendas 2027.',
            art, FAQ, calc=calc)
add_top(out, [('Por', 'Calculadoras Hong Life'), ('Verificado', CHK), ('Fontes', 'INE, BCE, Portal da Habitação')],
        [('form', 'Calculadora'), ('exemplos', 'Exemplos'), ('numeros', 'Números oficiais'), ('como', 'Como funciona a conta'), ('dicas', 'Dicas e erros comuns'), ('faq', 'Perguntas frequentes')],
        'Nesta página', views=('#out', 'pt'))
print(out)
