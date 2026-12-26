import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, faq_html, add_top
P='/br/calculadora-gasto-combustivel.html'
CHK='3 de dezembro de 2026'
G,E,D=6.47,4.29,7.26   # ANP, preço médio Brasil, semana 15–21/11/2026

form='''<form class="card" id="form" onsubmit="return false"><h2>Seus dados</h2><label class="f"><span>Distância (km)</span><input id="dist" inputmode="decimal" value="500"><small>Só a ida. Marque «ida e volta» abaixo para dobrar.</small></label><label class="f"><span>Unidade de consumo</span><select id="cu"><option value="kml" selected>Quilômetros por litro (km/L)</option><option value="l100">Litros a cada 100 km (L/100 km)</option></select></label><label class="f"><span>Consumo do carro</span><input id="cons" inputmode="decimal" value="12"><small>Veja a etiqueta do Inmetro (cidade/estrada) ou o computador de bordo.</small></label><label class="f"><span>Preço do litro (R$)</span><input id="fp" inputmode="decimal" value="6,47"><small>6,47 = média nacional da gasolina comum na ANP (15 a 21/11/2026). Use o preço do seu posto.</small></label><label class="f"><span>Pedágios (R$, opcional)</span><input id="toll" inputmode="decimal" value="0"></label><label class="f"><span>Pessoas dividindo</span><input id="ppl" inputmode="decimal" value="2"></label><label class="chk"><input type="checkbox" id="rt"> Ida e volta</label></form>'''

calc='''function calc(){const d=Math.max(0,num('dist'))*($('rt').checked?2:1),cv=Math.max(0,num('cons')),u=$('cu').value,p=Math.max(0,num('fp')),toll=Math.max(0,num('toll')),n=Math.max(1,Math.round(num('ppl')));
 if(!d||!cv)return big(O.cost,mf2(0),'Informe a distância e o consumo');
 const v=u==='kml'?d/cv:d*cv/100,c=v*p,t=c+toll;
 return big(O.cost,mf2(c),O.pp+': '+mf2(t/n))+kv([[O.vol,nn(v,1)+' '+O.lit],['Distância total',nn(d,0)+' km'],['Custo por km',mf2(c/d)],['Pedágios',mf2(toll)],['Total com pedágios',mf2(t),'t'],[O.pp+' ('+n+')',mf2(t/n)]])+'<p class="note">O consumo real sobe com trânsito, ar-condicionado, carga, velocidade alta e subidas.</p>'}'''

def cost(d,kml,p): return d/kml*p
brl=lambda x:'R$ '+f"{x:,.2f}".replace(',','X').replace('.',',').replace('X','.')
rows=[]
for lab,d,kg,ke in [('Viagem curta',100,12,8.4),('Fim de semana',300,12,8.4),('Viagem longa',500,12,8.4),('Ida e volta longa',1000,14,9.8)]:
    rows.append([lab,f'{d} km',f'{kg} km/L',brl(cost(d,kg,G)),f'{str(ke).replace(".",",")} km/L',brl(cost(d,ke,E))])
dflt=cost(500,12,G)
print(rows,dflt)
def r(x): return brl(x)
fig=[['Gasolina comum – preço médio Brasil','R$ 6,47 por litro','Média da semana de 15 a 21/11/2026 (ANP). Muda por estado e por posto.'],
     ['Etanol hidratado – preço médio Brasil','R$ 4,29 por litro','Mesma pesquisa da ANP.'],
     ['Óleo diesel S10 – preço médio Brasil','R$ 7,26 por litro','Mesma pesquisa da ANP.'],
     ['Etanol anidro misturado na gasolina','32% (E32)','Obrigatório desde 1º/8/2026 (Resolução CNPE nº 9/2026, por 180 dias).'],
     ['Etiqueta do Inmetro (PBE Veicular)','km/L na cidade e na estrada','Mostra o consumo com gasolina e com etanol, para comparar.']]

FAQ=[
("Como calcular o gasto de combustível de uma viagem?",f"Divida os quilômetros pelo consumo em km/L e multiplique pelo preço do litro. Exemplo: 500 km ÷ 12 km/L = 41,7 litros. Com gasolina a R$ 6,47, são {r(dflt)}."),
("Quanto gasto de gasolina em 100 km?",f"Um carro que faz 12 km/L usa 8,3 litros a cada 100 km. Com a gasolina a R$ 6,47 (média ANP), são {r(cost(100,12,G))}. Se faz 10 km/L, são {r(cost(100,10,G))}."),
("Vale mais a pena abastecer com etanol ou gasolina?",f"Compare o custo por quilômetro. Com os preços médios da ANP, um carro que faz 12 km/L na gasolina gasta {r(G/12)} por km. Se faz 8,4 km/L no etanol, gasta {r(E/8.4)} por km. O etanol só compensa se o custo por km for menor. Muitos Procons usam a regra de que o etanol deve custar no máximo 70% da gasolina; na média ANP, ele está em 66%."),
("Como converter L/100 km em km/L?","Divida 100 pelo número. 8 L/100 km = 12,5 km/L. E ao contrário: 100 ÷ 12 km/L = 8,3 L/100 km. Na calculadora, você pode escolher a unidade."),
("Como dividir a gasolina da viagem entre amigos?",f"Some combustível e pedágios e divida pelo número de pessoas. Exemplo: {r(dflt)} de gasolina + R$ 80,00 de pedágio = {r(dflt+80)}. Entre 4 pessoas, {r((dflt+80)/4)} para cada uma."),
("Por que meu carro gasta mais do que a etiqueta do Inmetro?","A etiqueta é medida em teste padrão. Trânsito, ar-condicionado, carro cheio, pneu murcho e velocidade alta aumentam o consumo. Para saber o seu consumo real: encha o tanque, zere o hodômetro e, no próximo abastecimento, divida os km rodados pelos litros colocados."),
]

art=f'''<h2 id="figures">Preços e regras oficiais (dezembro de 2026)</h2>
'''+table(['Item','Valor','O que significa'],fig)+f'''
<h2 id="ex">Exemplos: quanto custa a viagem</h2>
<div id="examples">'''+table(['Viagem','Distância','Consumo na gasolina','Custo com gasolina (R$ 6,47)','Consumo no etanol','Custo com etanol (R$ 4,29)'],rows)+f'''</div>
<ul><li><b>500 km a 12 km/L</b> usam 41,7 litros. Com gasolina a R$ 6,47: <b>{r(dflt)}</b>, ou {r(dflt/2)} por pessoa se forem duas.</li>
<li><b>Ida e volta</b> de 500 km (1.000 km) custa o dobro: <b>{r(dflt*2)}</b>, sem pedágio.</li>
<li><b>Diesel S10</b> a R$ 7,26 numa caminhonete que faz 10 km/L: 500 km custam {r(cost(500,10,D))}.</li></ul>
<p class="note">Os consumos de 12 e 8,4 km/L são exemplos, não dados de um carro específico. Preços: médias nacionais da ANP. Cálculos com a fórmula desta calculadora.</p>
<h2 id="how">Como se calcula, de um jeito fácil</h2>
<p>Exemplo: viagem de 300 km, carro que faz 12 km/L, gasolina a R$ 6,47.</p>
<ul><li>Litros: 300 ÷ 12 = <b>25 litros</b>.</li>
<li>Custo: 25 × R$ 6,47 = <b>{r(25*G)}</b>.</li>
<li>Entre 3 pessoas: {r(25*G/3)} para cada uma.</li></ul>
<p><b>km/L</b> diz quantos quilômetros o carro anda com 1 litro. Quanto maior, mais econômico. <b>L/100 km</b> diz quantos litros ele gasta a cada 100 km. Quanto menor, mais econômico.</p>
<h2 id="tips">Dicas e erros comuns</h2>
<ul><li><b>Use o consumo de estrada</b> para viagens e o de cidade para o dia a dia. A etiqueta do Inmetro mostra os dois.</li>
<li><b>No etanol o carro faz menos km/L.</b> Não use o mesmo consumo para os dois combustíveis.</li>
<li><b>Não esqueça os pedágios</b>: em viagens longas eles podem pesar mais que a diferença entre combustíveis.</li>
<li><b>Preço muda por estado.</b> A média nacional é só uma referência. Coloque o preço do posto onde vai abastecer.</li></ul>
'''+faq_html(FAQ,'Perguntas frequentes').replace('<h2 style="margin-top:22px">','<h2 id="faq" style="margin-top:22px">',1)+f'''
<p class="note">Fontes (verificado em {CHK}): <a href="https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arq-sintese-semanal/2026/sintese-precos-47.pdf" rel="nofollow">ANP – Síntese semanal do comportamento dos preços dos combustíveis (15 a 21/11/2026)</a>; <a href="https://www.gov.br/mme/pt-br/assuntos/conselhos-e-comites/cnpe/resolucoes-do-cnpe/2026/resolucao-9-dou.pdf" rel="nofollow">MME – Resolução CNPE nº 9/2026 (etanol anidro 32%)</a>; <a href="https://www.gov.br/inmetro/pt-br/assuntos/regulamentacao/avaliacao-da-conformidade/programa-brasileiro-de-etiquetagem/como-etiquetar-um-produto/guia-pbe-veicular" rel="nofollow">Inmetro – Guia PBE Veicular</a>; <a href="https://goias.gov.br/procon/procon-goias-divulga-pesquisa-de-combustiveis/" rel="nofollow">Procon Goiás – regra dos 70%</a>. Os cálculos usam a fórmula desta calculadora.</p>'''

out=build(P,'Calculadora de gasto com combustível 2026 – custo da viagem em km/L',
 'Calcule o gasto de gasolina, etanol ou diesel da viagem em km/L: litros, custo, pedágio, ida e volta e valor por pessoa. Preços médios ANP de novembro de 2026.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Por','Hong Life Calculators'),('Verificado em',CHK),('Fontes','ANP, MME, Inmetro')],
 [('form','Calculadora'),('figures','Preços oficiais'),('ex','Exemplos'),('how','Como se calcula'),('tips','Dicas'),('faq','Perguntas frequentes')],'Nesta página',('#examples','pt'))
print(out)
