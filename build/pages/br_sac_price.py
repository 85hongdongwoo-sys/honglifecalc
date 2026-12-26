"""Simulador de financiamento SAC x Price (BR) - enriched 2026-12-10.

Calculator: the original page ran the shared loan() in https://honglifecalc.com/assets/w2.js (data-page="loan"),
which always treated the annual rate as NOMINAL (rate/12). Brazilian banks and the CET quote annual EFFECTIVE rates,
so a user typing "11,5% a.a." got a higher monthly rate (0,9583% instead of 0,9112%). Fix (page-local only):
body data-page changed to "loanbr" so w2.js skips this page, and a page-local script (LOANJS below) runs instead,
same input ids (loan, rate, years, ins, sys) + new: rt (efetiva/nominal, default efetiva), extra (amortizacao
extra mensal, reduz prazo). The rate input became text/inputmode=decimal so "11,5" works.
Formula: i = (1+a)^(1/12)-1 (efetiva) or a/12 (nominal); Price pmt = P*i/(1-(1+i)^-n); SAC amort = P/n;
juros do mes = saldo*i; seguros = P*ins/12 por mes (estimativa simples, igual ao original).

Official figures checked 2026-12-10:
- BCB Copom: Selic 13,75% a.a. ("Copom maintains the Selic rate at 13.75% p.a.", bcb.gov.br/en/pressdetail/2695/nota).
- Res. CMN 4.676/2018 (texto compilado, normativos.bcb.gov.br Res_4676_v17_P.pdf): art. 13 I SFH limite de avaliacao
  R$ 2.250.000,00 (Res. CMN 5.255/2025; antes R$ 1.500.000); art. 13 II custo efetivo maximo 12% a.a. (juros, comissoes,
  encargos; sem seguros MIP/DFI e tarifas arts. 8-A e 14, par. 2); art. 6: cota ate 80% na aquisicao, ate 90% com SAC ou Sacre.
- MTE gov.br 26/11/2025: Conselho Curador do FGTS - FGTS em financiamentos de imoveis ate R$ 2,25 mi; 3 anos de FGTS,
  sem outro financiamento ativo no SFH, imovel para moradia propria.
- Lei 8.036/1990 art. 20 (planalto): V pagamento de parte das prestacoes (3 anos; ate 80% da prestacao; minimo 12 meses);
  VI liquidacao/amortizacao extraordinaria (intersticio minimo de 2 anos); VII aquisicao (3 anos, operacao financiavel no SFH);
  par. 3 um unico imovel.
- CDC Lei 8.078/1990 art. 52 par. 2: liquidacao antecipada total ou parcial com reducao proporcional dos juros.
- Res. CMN 3.516/2007 art. 1: vedada tarifa por liquidacao antecipada (pessoa natural, ME/EPP).
- Res. CMN 4.881/2020: CET inclui juros, tributos, tarifas, seguros e outras despesas; taxa percentual anual com 2 casas;
  informado antes da contratacao; publicidade com taxa deve mostrar o CET.
Left out (could not verify on an official site today; caixa.gov.br blocked): prazo maximo (420 meses) e idade-limite da Caixa,
limite de comprometimento de renda, taxas medias de mercado.
"""
import sys, re; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/br/financiamento-sac-price.html'
CHK = '10 de dezembro de 2026'
A = 0.115  # taxa de EXEMPLO (efetiva ao ano)


def mrate(a, ef=True): return (1 + a) ** (1 / 12) - 1 if ef else a / 12


def sim(P0, a, yrs, sy, ef=True, extra=0, lump=None, mode='prazo'):
    r = mrate(a, ef); n = round(yrs * 12); pmt = P0 * r / (1 - (1 + r) ** -n); am = P0 / n
    bal = P0; J = 0; first = last = None; k = 0
    while bal > 0.005 and k < 10000:
        k += 1; i = bal * r
        pr = min(am if sy == 'sac' else pmt - i, bal)
        x = min(extra, bal - pr)
        if lump and k == lump[0]: x += min(lump[1], bal - pr - x)
        bal -= pr + x; J += i
        if first is None: first = pr + i
        last = pr + i
        if lump and k == lump[0] and mode == 'parcela' and n - k > 0:
            pmt = bal * r / (1 - (1 + r) ** -(n - k)); am = bal / (n - k)
    return dict(first=first, last=last, juros=J, meses=k)


def br(x, d=2):
    s = f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return s


def R(x, d=2): return 'R$ ' + br(x, d)


def pct(x, d=2): return br(x * 100, d).rstrip('0').rstrip(',') + '%' if d else br(x * 100, 0) + '%'


# ---- examples ----
main_rows = []
for P0 in (200e3, 300e3, 500e3):
    for y in (30, 35):
        p = sim(P0, A, y, 'price'); s = sim(P0, A, y, 'sac')
        main_rows.append([R(P0, 0), f'{y} anos', R(p['first']), R(s['first']) + ' → ' + R(s['last']),
                          R(p['juros'], 0), R(s['juros'], 0)])
rate_rows = []
for a in (.10, .11, .115, .12):
    p = sim(300e3, a, 30, 'price'); s = sim(300e3, a, 30, 'sac')
    rate_rows.append([br(a * 100, 1).replace(',0', '') + '% a.a.', br(mrate(a) * 100, 4) + '% a.m.', R(p['first']), R(s['first']),
                      R(p['juros'], 0), R(s['juros'], 0)])
b_p = sim(300e3, A, 30, 'price'); b_s = sim(300e3, A, 30, 'sac')
ext_rows = []
for ex in (300, 500, 1000):
    e1 = sim(300e3, A, 30, 'price', extra=ex); e2 = sim(300e3, A, 30, 'sac', extra=ex)
    ext_rows.append([R(ex, 0) + ' por mês', f"{e1['meses']} meses", R(b_p['juros'] - e1['juros'], 0),
                     f"{e2['meses']} meses", R(b_s['juros'] - e2['juros'], 0)])
r = mrate(A)
J1 = 300e3 * r; AMS = 300e3 / 360; PMT = b_p['first']
# lump 30k after parcela 24
lp = {}
for sy in ('price', 'sac'):
    for mode in ('prazo', 'parcela'):
        lp[sy, mode] = sim(300e3, A, 30, sy, lump=(24, 30000), mode=mode)


def bal_after(sy, k):
    bal = 300e3; pm = PMT
    for _ in range(k):
        i = bal * r; bal -= (AMS if sy == 'sac' else pm - i)
    return bal


bP24, bS24 = bal_after('price', 24), bal_after('sac', 24)
newP = (bP24 - 30000) * r / (1 - (1 + r) ** -336)
oldS25 = AMS + bS24 * r; newS25 = (bS24 - 30000) / 336 + (bS24 - 30000) * r
b120P, b120S = bal_after('price', 120), bal_after('sac', 120)
cross = next(k for k in range(1, 361) if AMS + (300e3 - (k - 1) * AMS) * r < PMT)
nomP = sim(300e3, A, 30, 'price', ef=False)
p200 = sim(200e3, A, 30, 'price'); s200 = sim(200e3, A, 30, 'sac')
p500_35 = sim(500e3, A, 35, 'price'); p500_30 = sim(500e3, A, 30, 'price')

form = '''<form class="card" id="form" onsubmit="return false"><h2>Seus dados</h2>
<label class="f"><span>Valor financiado</span><div class="money"><input id="loan" inputmode="decimal" value="300.000"></div><small>Só a parte emprestada: valor do imóvel menos a entrada (e menos o FGTS, se usar).</small></label>
<div class="two"><label class="f"><span>Taxa de juros anual</span><div class="pct"><input id="rate" inputmode="decimal" value="11,5"></div></label>
<label class="f"><span>Prazo (anos)</span><input id="years" inputmode="decimal" value="30"></label></div>
<label class="f"><span>Tipo de taxa</span><select id="rt"><option value="ef" selected>Efetiva ao ano</option><option value="nom">Nominal ao ano (÷ 12)</option></select><small>Veja na proposta qual das duas o banco informou. 11,5% é só um exemplo.</small></label>
<label class="f"><span>Seguros e taxas (% ao ano)</span><div class="pct"><input id="ins" inputmode="decimal" value="0,3"></div><small>Estimativa simples sobre o valor financiado. Coloque 0 para ver só os juros.</small></label>
<label class="f"><span>Amortização extra por mês (opcional)</span><div class="money"><input id="extra" inputmode="decimal" value="0"></div><small>Valor pago a mais todo mês para encurtar o prazo.</small></label>
<label class="f"><span>Sistema</span><div class="seg"><label><input type="radio" name="sys" value="price" checked>Price (parcela fixa)</label><label><input type="radio" name="sys" value="sac">SAC (parcela decrescente)</label></div></label></form>'''

LOANJS = r'''<script>(function(){'use strict';
const $=id=>document.getElementById(id);
const num=id=>{const e=$(id);if(!e)return 0;let t=String(e.value).trim().replace(/[^\d.,-]/g,'');const last=Math.max(t.lastIndexOf('.'),t.lastIndexOf(','));
 if(last>=0){const after=t.length-last-1;if(after===3&&!(t.includes('.')&&t.includes(',')))t=t.replace(/[.,]/g,'');else t=t.slice(0,last).replace(/[.,]/g,'')+'.'+t.slice(last+1)}
 const v=parseFloat(t);return isFinite(v)?v:0};
const m=(x,d)=>new Intl.NumberFormat('pt-BR',{style:'currency',currency:'BRL',minimumFractionDigits:d??2,maximumFractionDigits:d??2}).format(x);
const pn=(x,d)=>new Intl.NumberFormat('pt-BR',{minimumFractionDigits:d,maximumFractionDigits:d}).format(x)+'%';
const kv=rows=>'<div class="kv">'+rows.map(r=>`<div class="${r[2]||''}">${r[0]}</div><div class="${r[2]||''}">${r[1]}</div>`).join('')+'</div>';
const big=(l,v,s)=>`<div class="big"><span>${l}</span><b>${v}</b>${s?`<em>${s}</em>`:''}</div>`;
const bar=parts=>{const tot=parts.reduce((s,p)=>s+Math.max(0,p[1]),0)||1;return '<div class="bar">'+parts.map(p=>`<i style="width:${Math.max(0,p[1])/tot*100}%;background:${p[2]}"></i>`).join('')+'</div><div class="legend">'+parts.map(p=>`<span style="--c:${p[2]}">${p[0]} ${m(p[1])}</span>`).join('')+'</div>'};
function sim(P,r,n,sys,extra){let bal=P,J=0,first=0,last=0,k=0,yi=0,yp=0;const rows=[];const pmt=r?P*r/(1-Math.pow(1+r,-n)):P/n,am=P/n;
 while(bal>0.005&&k<1200){k++;const i=bal*r;let pr=Math.min(sys==='sac'?am:pmt-i,bal);const x=Math.min(extra,bal-pr);if(k===1)first=pr+i;last=pr+i;bal-=pr+x;J+=i;yi+=i;yp+=pr+x;
  if(k%12===0||bal<=0.005){rows.push([Math.ceil(k/12),yi,yp,Math.max(0,bal)]);yi=yp=0}}
 return {first,last,J,k,rows}}
function run(){const P=num('loan'),a=num('rate')/100,n=Math.max(1,Math.round(num('years')*12)),ef=$('rt').value==='ef',ins=num('ins')/100/12,extra=Math.max(0,num('extra'));
 const sysEl=document.querySelector('input[name="sys"]:checked'),sys=sysEl?sysEl.value:'price';
 const r=ef?Math.pow(1+a,1/12)-1:a/12,aef=Math.pow(1+r,12)-1;
 if(!(P>0)){$('out').innerHTML='';return}
 const s=sim(P,r,n,sys,extra),base=extra>0?sim(P,r,n,sys,0):s,sp=sim(P,r,n,'price',0),ss=sim(P,r,n,'sac',0),seg=P*ins,insT=seg*s.k;
 let h=big(sys==='sac'?'Primeira parcela':'Parcela mensal',m(s.first+seg),sys==='sac'?'Última parcela '+m(s.last+seg):'Total de juros '+m(s.J));
 const rows=[['Taxa ao mês',pn(r*100,4)],['Taxa efetiva ao ano',pn(aef*100,2)],['Valor financiado',m(P)],['Total de juros',m(s.J)],['Seguros e taxas (estimativa)',m(insT)]];
 if(seg>0)rows.push(['Parcela sem seguros',m(s.first)+(sys==='sac'?' → '+m(s.last):'')]);
 if(extra>0)rows.push(['Prazo com amortização extra',s.k+' meses ('+(n-s.k)+' a menos)','pos'],['Juros economizados',m(base.J-s.J),'pos']);
 rows.push(['Total pago',m(P+s.J+insT),'t']);h+=kv(rows);
 h+=bar([['Empréstimo',P,'#1F5FD1'],['Juros',s.J,'#C2413A'],['Seguros',insT,'#B8862B']]);
 h+='<h3 style="margin:16px 0 6px;font-size:15px">Price × SAC com a mesma taxa e prazo</h3>'+kv([['Price: parcela fixa',m(sp.first)],['Price: total de juros',m(sp.J)],['SAC: primeira → última',m(ss.first)+' → '+m(ss.last)],['SAC: total de juros',m(ss.J)],['A SAC economiza em juros',m(sp.J-ss.J),'pos']]);
 h+='<div class="scroll"><table class="tbl"><thead><tr><th>Ano</th><th>Juros</th><th>Amortização</th><th>Saldo devedor</th></tr></thead><tbody>'+s.rows.map(x=>`<tr><td>${x[0]}</td><td>${m(x[1],0)}</td><td>${m(x[2],0)}</td><td>${m(x[3],0)}</td></tr>`).join('')+'</tbody></table></div>';
 h+='<p class="note">Parcelas sem correção monetária (TR ou IPCA). Valores de seguros são uma estimativa; o número oficial é o CET da proposta do banco.</p>';
 $('out').innerHTML=h}
const f=$('form');const go=()=>{try{run()}catch(e){console.error(e)}};f.addEventListener('input',go);f.addEventListener('change',go);
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();})();</script>'''

art = f'''
<h2 id="tabela">Parcela e juros: SAC e Price lado a lado</h2>
<p>A tabela abaixo usa uma taxa de exemplo de <b>11,5% ao ano</b> (efetiva), sem seguros e sem correção pela TR. Mude a taxa no simulador para ver o seu caso. Na SAC aparecem duas parcelas: a primeira, que é a mais alta, e a última, que é a mais baixa.</p>
{table(['Valor financiado', 'Prazo', 'Price: parcela fixa', 'SAC: 1ª → última', 'Juros Price', 'Juros SAC'], main_rows)}
<p>Repare no financiamento de R$ 500 mil. Passar de 30 para 35 anos na Price baixa a parcela só {R(p500_30['first'] - p500_35['first'])}, mas acrescenta {R(p500_35['juros'] - p500_30['juros'], 0)} de juros. Cinco anos a mais quase não aliviam o mês e custam caro no total.</p>

<h2 id="exemplo">Um exemplo contado mês a mês: R$ 300 mil em 30 anos</h2>
<p>Com 11,5% ao ano, a taxa do mês é {br(r * 100, 4)}%. No primeiro mês, o banco cobra juros sobre os R$ 300 mil inteiros: {R(J1)}. Esse valor é igual nas duas tabelas. O que muda é quanto da dívida você devolve junto.</p>
<p>Na <b>SAC</b> (Sistema de Amortização Constante) você devolve sempre a mesma parte da dívida: R$ 300.000 ÷ 360 meses = {R(AMS)}. A primeira parcela fica em {R(AMS)} + {R(J1)} = {R(b_s['first'])}. Como o saldo cai todo mês, os juros caem também, e a última parcela é de apenas {R(b_s['last'])}.</p>
<p>Na <b>Price</b> (também chamada de Tabela Price ou sistema francês) a parcela é calculada para ser igual do começo ao fim: {R(PMT)}. No primeiro mês, {R(J1)} são juros e só {R(PMT - J1)} abatem a dívida. Por isso o saldo da Price demora a cair. Depois de 10 anos ainda restam cerca de {R(b120P, 0)} de dívida; na SAC restam {R(b120S, 0)}.</p>
<p>A parcela da SAC fica menor que a da Price a partir do mês {cross}, ou seja, no nono ano. No fim, a Price custa {R(b_p['juros'], 0)} de juros e a SAC {R(b_s['juros'], 0)}. A diferença é de <b>{R(b_p['juros'] - b_s['juros'], 0)}</b>.</p>

<h2 id="taxas">E se a taxa for outra?</h2>
<p>Meio ponto de juros parece pouco, mas em 30 anos faz diferença. Mesmo exemplo de R$ 300 mil e 360 meses:</p>
{table(['Taxa efetiva', 'Taxa ao mês', 'Parcela Price', '1ª parcela SAC', 'Juros Price', 'Juros SAC'], rate_rows)}

<h2 id="qual">Qual é melhor, SAC ou Price?</h2>
<p>Se a primeira parcela da SAC cabe no seu orçamento com folga, a SAC costuma ser a escolha mais barata. Você paga menos juros, a dívida cai mais rápido e, se precisar vender o imóvel em poucos anos, deve menos ao banco.</p>
<p>A Price faz sentido quando a renda está apertada no começo e você prefere uma parcela previsível. Ela também é comum em financiamento de carro. Só não vale escolher a Price pensando apenas na parcela menor: no exemplo de R$ 200 mil, a parcela inicial é {R(s200['first'] - p200['first'])} menor, mas os juros totais sobem {R(p200['juros'] - s200['juros'], 0)}.</p>
<p>Tem um detalhe das regras do SFH que pesa a favor da SAC. Na compra de imóvel residencial, o banco pode financiar até 80% do valor do imóvel; com SAC (ou Sacre) esse teto sobe para 90%. Quem tem pouca entrada pode depender disso.</p>
<p>E o aperto da SAC é só no começo. Um bom teste: some a primeira parcela da SAC aos seus outros gastos fixos. Se sobrar dinheiro no fim do mês, vá de SAC. Se não sobrar, a Price com amortizações extras quando der é um meio-termo razoável.</p>

<h2 id="anual-mensal">Taxa ao ano e taxa ao mês: nominal ou efetiva?</h2>
<p>Banco no Brasil costuma mostrar a taxa de duas formas. A <b>nominal</b> é a taxa anual dividida por 12. A <b>efetiva</b> é a que realmente acontece quando os juros de cada mês se acumulam sobre os do mês anterior.</p>
<p>Um exemplo: 1% ao mês dá 12% ao ano nominal, mas 1,01 elevado a 12 dá 12,68% ao ano efetiva. No sentido contrário, 11,5% ao ano efetiva vira {br(r * 100, 4)}% ao mês, e não 0,9583% (que seria 11,5 ÷ 12).</p>
<p>Parece detalhe, mas não é. Se você digitar 11,5% e o simulador tratar como nominal, a parcela Price de R$ 300 mil em 30 anos sobe de {R(PMT)} para {R(nomP['first'])}. Por isso o simulador tem a opção "Tipo de taxa". Olhe na proposta qual das duas o banco informou. Na dúvida, use a efetiva: é ela que aparece no CET.</p>
<p>A conta para converter é simples. Taxa mensal = (1 + taxa anual)<sup>1/12</sup> − 1. Taxa anual efetiva = (1 + taxa mensal)<sup>12</sup> − 1.</p>

<h2 id="cet">CET: o custo que importa</h2>
<p>CET quer dizer Custo Efetivo Total. É uma taxa ao ano que junta juros, tributos, tarifas, seguros e outras despesas cobradas no financiamento. Pela Resolução CMN nº 4.881/2020, o banco precisa informar o CET antes de você assinar, com a planilha que mostra cada parte do custo em reais. Anúncio que mostra taxa de juros também precisa mostrar o CET.</p>
<p>No financiamento de imóvel, os seguros obrigatórios mais comuns são o MIP (morte e invalidez permanente) e o DFI (danos físicos ao imóvel). O MIP costuma variar com a idade de quem financia. Por isso duas pessoas com a mesma taxa de juros podem ter CETs diferentes.</p>
<p>Na hora de comparar bancos, compare o CET, não a taxa de juros da propaganda. Uma taxa 0,3 ponto menor com seguro mais caro pode sair igual ou pior.</p>

<h2 id="selic">Taxa Selic hoje e o seu financiamento</h2>
<p>A meta da taxa Selic está em <b>13,75% ao ano</b>, segundo o último comunicado do Copom, do Banco Central. A Selic é a taxa básica da economia e influencia o preço do crédito novo.</p>
<p>Mas atenção: se o seu contrato tem taxa fixa, a parcela não muda quando a Selic sobe ou cai. O que pode mudar a parcela é a correção monetária prevista no contrato (TR ou IPCA, por exemplo), que este simulador não inclui. Se a Selic cair muito depois que você assinou, vale pedir proposta de portabilidade para outro banco e comparar o CET.</p>

<h2 id="sfh">Regras do SFH em 2026</h2>
<p>O SFH (Sistema Financeiro da Habitação) é o conjunto de regras do financiamento habitacional com condições reguladas. As principais, pela Resolução CMN nº 4.676/2018, com a mudança feita pela Resolução CMN nº 5.255/2025:</p>
{table(['Regra', 'Valor'], [
    ['Valor máximo de avaliação do imóvel', 'R$ 2.250.000 (antes: R$ 1.500.000)'],
    ['Custo efetivo máximo (juros, comissões e encargos)', '12% ao ano, sem contar os seguros MIP e DFI e algumas tarifas'],
    ['Parte financiada na compra de imóvel residencial', 'até 80% do valor; até 90% com SAC ou Sacre'],
])}
<p>Imóvel acima de R$ 2,25 milhões ainda pode ser financiado, mas fora do SFH, no chamado SFI (Sistema de Financiamento Imobiliário). Fora do SFH também não vale o teto de 12% ao ano.</p>

<h2 id="fgts">Como usar o FGTS no financiamento</h2>
<p>O FGTS pode entrar de três jeitos: na entrada, para abater o saldo devedor ou para pagar parte das parcelas. As regras básicas estão no art. 20 da Lei 8.036/1990:</p>
<ul>
<li>é preciso ter pelo menos <b>3 anos</b> de trabalho com FGTS, somando empresas diferentes;</li>
<li>a operação tem de ser financiável pelas regras do SFH, e o imóvel é para morar;</li>
<li>para amortizar ou quitar o saldo, cada uso precisa de um intervalo mínimo de 2 anos;</li>
<li>para pagar parcelas, o FGTS cobre no máximo 80% de cada parcela, durante pelo menos 12 meses.</li>
</ul>
<p>Em novembro de 2025 o Conselho Curador do FGTS liberou o uso do fundo para imóveis de até R$ 2,25 milhões, acompanhando o novo teto do SFH. Segundo o Ministério do Trabalho e Emprego, quem usa o FGTS não pode ter outro financiamento ativo no SFH. A Caixa, que é o agente operador do FGTS, confere os demais detalhes no pedido.</p>
<p>No simulador, se o FGTS vai para a entrada, basta tirar esse valor do campo "Valor financiado". Se for amortizar depois, veja a próxima seção.</p>

<h2 id="amortizar">Amortização extraordinária: reduzir prazo ou parcela?</h2>
<p>Pagar uma parte da dívida antes do tempo é um direito. O Código de Defesa do Consumidor (art. 52, § 2º) garante a liquidação antecipada, total ou parcial, com redução proporcional dos juros. E a Resolução CMN nº 3.516/2007 proíbe o banco de cobrar tarifa por isso.</p>
<p>Ao amortizar, o banco pergunta se você quer reduzir o prazo ou o valor da parcela. Veja o que acontece com R$ 30 mil (pode ser do FGTS) depois da 24ª parcela, no exemplo de R$ 300 mil, 11,5% ao ano e 30 anos:</p>
{table(['Escolha', 'Price', 'SAC'], [
    ['Sem amortizar', f"360 meses · juros {R(b_p['juros'], 0)}", f"360 meses · juros {R(b_s['juros'], 0)}"],
    ['Reduzir o prazo', f"{lp['price', 'prazo']['meses']} meses · juros {R(lp['price', 'prazo']['juros'], 0)}", f"{lp['sac', 'prazo']['meses']} meses · juros {R(lp['sac', 'prazo']['juros'], 0)}"],
    ['Reduzir a parcela', f"parcela {R(PMT)} → {R(newP)} · juros {R(lp['price', 'parcela']['juros'], 0)}", f"25ª parcela {R(oldS25)} → {R(newS25)} · juros {R(lp['sac', 'parcela']['juros'], 0)}"],
])}
<p>Reduzir o prazo economiza muito mais juros. Na Price, os mesmos R$ 30 mil cortam {360 - lp['price', 'prazo']['meses']} meses do contrato. Reduzir a parcela só compensa quando o orçamento do mês está apertado de verdade.</p>
<p>Também dá para amortizar um pouco todo mês. O campo "Amortização extra por mês" do simulador faz essa conta, sempre reduzindo o prazo:</p>
{table(['Extra todo mês', 'Price: prazo', 'Price: juros a menos', 'SAC: prazo', 'SAC: juros a menos'], ext_rows)}
<p>Na Price o efeito é maior porque, no começo, quase toda a parcela é juros. Qualquer valor extra vai direto para o saldo.</p>

<h2 id="erros">Erros comuns na simulação</h2>
<p>O mais comum é simular o valor do imóvel em vez do valor financiado. Se o imóvel custa R$ 400 mil e você dá R$ 100 mil de entrada, simule R$ 300 mil.</p>
<p>Outro erro é esquecer o seguro e a correção. A parcela que o banco mostra inclui MIP, DFI e às vezes uma tarifa de administração. E, em contrato com TR ou IPCA, o saldo é corrigido, então as parcelas reais podem ficar um pouco diferentes das deste simulador.</p>
<p>Por fim, cuidado com o prazo longo como solução para tudo. Ele baixa pouco a parcela e aumenta muito os juros, como mostra a tabela lá em cima.</p>
'''

FAQ = [
    ('Qual é melhor, SAC ou Price?', f"Na maioria dos casos, a SAC, porque paga menos juros: em R$ 300 mil por 30 anos a 11,5% ao ano, são {R(b_s['juros'], 0)} contra {R(b_p['juros'], 0)} na Price. A Price só vale a pena se a primeira parcela da SAC ({R(b_s['first'])}) não couber no orçamento."),
    ('Qual a parcela de um financiamento de R$ 300 mil em 30 anos?', f"Com taxa efetiva de 11,5% ao ano e sem seguros: {R(PMT)} fixos na Price, ou {R(b_s['first'])} na primeira parcela da SAC, caindo até {R(b_s['last'])}. Seguros e correção pela TR mudam um pouco esses valores."),
    ('Qual a parcela de um financiamento de R$ 200 mil?', f"Em 30 anos a 11,5% ao ano: {R(p200['first'])} na Price ou {R(s200['first'])} na primeira parcela da SAC. Em 35 anos a Price cai para {R(sim(200e3, A, 35, 'price')['first'])}, mas os juros sobem bastante."),
    ('Por que a parcela da SAC diminui?', 'Porque a parte da dívida paga todo mês é sempre a mesma, e os juros são cobrados sobre um saldo cada vez menor. A cada mês os juros caem um pouco, e a parcela cai junto.'),
    ('Como transformar taxa anual em taxa mensal?', f"Para taxa efetiva: (1 + taxa anual)^(1/12) − 1. Assim, 11,5% ao ano vira {br(r * 100, 4)}% ao mês. Se a taxa informada for nominal, basta dividir por 12."),
    ('O que é CET no financiamento?', 'É o Custo Efetivo Total: uma taxa anual que soma juros, tributos, tarifas e seguros. O banco é obrigado a informar o CET antes da assinatura (Resolução CMN 4.881/2020). É o melhor número para comparar propostas.'),
    ('Qual é o limite do imóvel no SFH em 2026?', 'R$ 2,25 milhões de valor de avaliação, pela Resolução CMN 5.255/2025. Antes o limite era R$ 1,5 milhão. No SFH o custo efetivo, sem os seguros, não pode passar de 12% ao ano.'),
    ('Posso usar o FGTS para amortizar o financiamento?', 'Sim, se tiver pelo menos 3 anos de trabalho com FGTS e o financiamento for do SFH. Para amortizar ou quitar o saldo, é preciso esperar 2 anos entre um uso e outro. O FGTS também pode pagar até 80% de cada parcela, por no mínimo 12 meses.'),
    ('É melhor amortizar reduzindo o prazo ou a parcela?', f"Reduzindo o prazo, se a parcela atual cabe no orçamento. No exemplo de R$ 300 mil na Price, R$ 30 mil amortizados no 2º ano cortam {360 - lp['price', 'prazo']['meses']} meses e baixam os juros para {R(lp['price', 'prazo']['juros'], 0)}; reduzindo a parcela, os juros ficam em {R(lp['price', 'parcela']['juros'], 0)}."),
    ('O banco pode cobrar taxa para quitar antes?', 'Não. A Resolução CMN 3.516/2007 proíbe tarifa por liquidação antecipada para pessoas físicas, e o Código de Defesa do Consumidor garante a redução proporcional dos juros.'),
    ('A Selic alta muda a minha parcela?', 'Não, se o contrato tem taxa fixa. A Selic (hoje em 13,75% ao ano) afeta o preço dos financiamentos novos. A sua parcela só muda pela correção prevista no contrato, como TR ou IPCA.'),
]

art += '<h2 id="faq" style="margin-top:22px">Perguntas frequentes</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Fontes (verificadas em {CHK}): <a href="https://www.bcb.gov.br/en/pressdetail/2695/nota" rel="nofollow">Banco Central – comunicado do Copom (Selic 13,75% a.a.)</a>; <a href="https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50628/Res_4676_v17_P.pdf" rel="nofollow">Resolução CMN nº 4.676/2018, texto compilado (SFH)</a>; <a href="https://www.bcb.gov.br/content/estabilidadefinanceira/especialnor/Resolu%C3%A7%C3%A3o4881.pdf" rel="nofollow">Resolução CMN nº 4.881/2020 (CET)</a>; <a href="https://normativos.bcb.gov.br/Lists/Normativos/Attachments/48006/Res_3516_v3_P.pdf" rel="nofollow">Resolução CMN nº 3.516/2007</a>; <a href="https://www.planalto.gov.br/ccivil_03/leis/l8036consol.htm" rel="nofollow">Lei 8.036/1990 (FGTS)</a>; <a href="https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm" rel="nofollow">Código de Defesa do Consumidor</a>; <a href="https://www.gov.br/trabalho-e-emprego/pt-br/noticias-e-conteudo/2025/novembro/fgts-podera-ser-usado-em-financiamentos-imobiliarios-de-ate-r-2-25-milhoes" rel="nofollow">Ministério do Trabalho e Emprego – FGTS até R$ 2,25 milhões</a>. Exemplos calculados com a fórmula deste simulador; taxa de 11,5% a.a. é só exemplo. Informação geral, não é consultoria financeira.</p>'''

TITLE = 'Simulador SAC ou Price 2026: Parcela, Juros e Amortização'
DESC = 'Compare SAC e Tabela Price em 2026: primeira e última parcela, total de juros, taxa anual em mensal, CET, FGTS e amortização extra. Teto do SFH: R$ 2,25 mi.'

if __name__ == '__main__':
    for x in (main_rows, rate_rows, ext_rows): print(x)
    print(lp, newP, oldS25, newS25, cross, b120P, b120S)
    out = build(P, TITLE, DESC, art, FAQ, form=form)
    s = open(out, encoding='utf-8').read()
    s = s.replace('<body data-page="loan">', '<body data-page="loanbr">', 1)
    s = s.replace('<script src="https://honglifecalc.com/assets/w2.js">\n</script>', '<script src="https://honglifecalc.com/assets/w2.js"></script>', 1)
    assert 'data-page="loanbr"' in s
    s = re.sub(r'(<script src="https://honglifecalc.com/assets/w2.js">\s*</script>)', lambda mm: mm.group(1) + LOANJS, s, count=1)
    assert LOANJS[:30] in s
    open(out, 'w', encoding='utf-8').write(s)
    add_top(out, [('Por', 'Hong Life Calculators'), ('Verificado em', CHK), ('Fontes', 'Banco Central, CMN, Lei do FGTS, MTE')],
            [('form', 'Simulador'), ('tabela', 'SAC e Price lado a lado'), ('exemplo', 'Exemplo mês a mês'), ('taxas', 'Outras taxas'),
             ('qual', 'Qual é melhor?'), ('anual-mensal', 'Taxa anual em mensal'), ('cet', 'CET'), ('selic', 'Selic hoje'),
             ('sfh', 'Regras do SFH'), ('fgts', 'Uso do FGTS'), ('amortizar', 'Amortização extra'), ('erros', 'Erros comuns'),
             ('faq', 'Perguntas frequentes')], 'Nesta página', ('#out', 'pt'))
    print(out)
