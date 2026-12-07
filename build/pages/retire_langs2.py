"""Retirement-capital pages br / it (2026-12-07) — same calc as build/pages/retire_langs.py
(target = yearly amount / withdrawal rate; savings grow monthly: b = b*(1+r/1200) + m).
Examples use the page's own formula (re-implemented below, cross-checked in Playwright against #out).
'0 %' and 'never reached' messages are fixed at deploy by build/patch_retire_never.py (already in pages.yml).
Official figures checked 7 Dec 2026 (see the sources line of each page)."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top


def years(E, w, S, m, r):
    t = E / (w / 100); i = r / 1200; b = S; k = 0
    while b < t and k < 1200: b = b * (1 + i) + m; k += 1
    return t, Decimal(k) / 12


def y1(x):
    v = str(x.quantize(Decimal('0.1'), ROUND_HALF_UP))
    return (v[:-2] if v.endswith('.0') else v).replace('.', ',')


def dots(x): return f"{round(x):,}".replace(',', '.')
def brl(x): return 'R$ ' + dots(x)
def eur(x): return dots(x) + ' €'
def pct(x): return f'{x:g}'.replace('.', ',') + '%'


def ex_rows(X, M):
    rows = []
    for lab, E, w, S, m, r in X:
        t, k = years(E, w, S, m, r)
        rows.append([lab, M(E), pct(w), M(S), M(m), pct(r), M(t), y1(k)])
    return rows


L = {}
# =================================================================== Brazil (pt-BR)
BRX = [('Renda extra de R$ 2.000/mês', 24000, 4, 100000, 2000, 5),
       ('Renda extra de R$ 3.000/mês', 36000, 4, 100000, 2000, 5),
       ('Renda extra de R$ 5.000/mês', 60000, 4, 100000, 2000, 5),
       ('R$ 5.000/mês, retirada mais segura de 3,5%', 60000, 3.5, 100000, 2000, 5),
       ('R$ 3.000/mês com rentabilidade real de 3%', 36000, 4, 100000, 2000, 3),
       ('R$ 3.000/mês aportando R$ 3.000', 36000, 4, 100000, 3000, 5),
       ('R$ 3.000/mês começando do zero', 36000, 4, 0, 2000, 5),
       ('Valores que vêm na calculadora', 220000, 4, 280000, 5500, 6)]
BR_HEAD = ['Exemplo', 'Renda por ano', 'Retirada', 'Patrimônio hoje', 'Aporte mensal', 'Rentab. real', 'Patrimônio necessário', 'Anos até lá']

BR_ART = '''<h2 id="inss">Primeiro, quanto o INSS vai pagar?</h2>
<p>A calculadora pede só a renda que você quer <i>além</i> do INSS. Então vale começar estimando a aposentadoria pública. Desde a Reforma da Previdência (Emenda Constitucional 103, de novembro de 2019), quem começou a contribuir depois dela segue a regra permanente. Quem já contribuía antes pode usar uma das regras de transição, que endurecem um pouco a cada 1º de janeiro.</p>
''' + table(['Regra (INSS, setor privado)', '2026', '2027', 'O que significa'], [
    ['Regra permanente (aposentadoria programada)', 'Mulher 62 anos e 15 anos de contribuição; homem 65 anos e 20 anos', 'igual', 'Vale para quem se filiou a partir de 13/11/2019. Homem que já contribuía antes precisa de 15 anos.'],
    ['Transição por idade mínima progressiva', 'Mulher 59 anos e 6 meses; homem 64 anos e 6 meses', 'Mulher 60; homem 65', 'Exige 30 anos de contribuição (mulher) ou 35 (homem). A idade sobe 6 meses por ano.'],
    ['Transição por pontos (idade + tempo)', 'Mulher 93; homem 103', 'Mulher 94; homem 104', 'Some sua idade e seus anos de contribuição. Sobe 1 ponto por ano. Mínimo de 30/35 anos de contribuição.'],
    ['Pedágio de 50%', 'sem idade mínima', 'igual', 'Só para quem estava a até 2 anos de se aposentar em novembro de 2019. Trabalha o que faltava + 50%.'],
    ['Pedágio de 100%', 'Mulher 57 anos; homem 60 anos', 'igual', 'Trabalha o dobro do tempo que faltava em 2019. Paga 100% da média.'],
    ['Teto do INSS', 'R$ 8.475,55 por mês', '—', 'Maior valor que o INSS paga e maior salário sobre o qual você contribui.'],
    ['Piso (salário mínimo)', 'R$ 1.621,00 por mês', '—', 'Nenhuma aposentadoria do INSS fica abaixo disso.']]) + '''
<p>O valor segue uma conta simples. O INSS faz a média de todos os seus salários de contribuição desde julho de 1994 e paga <b>60%</b> dessa média. Cada ano a mais além do mínimo (15 anos para mulher, 20 para homem) acrescenta 2 pontos percentuais.</p>
<ul><li>Homem com 35 anos de contribuição e média de R$ 4.000: 60% + 15 × 2% = 90%, ou seja, R$ 3.600 por mês.</li>
<li>Mulher com 30 anos de contribuição e a mesma média: também 60% + 15 × 2% = 90%, R$ 3.600.</li>
<li>Homem com só 20 anos e média de R$ 3.000: fica nos 60%, R$ 1.800.</li>
<li>Quem ganhou sempre perto do teto não recebe mais que R$ 8.475,55, mesmo com 40 anos de carnê.</li></ul>
<p>Para ver o seu número de verdade, entre no Meu INSS e use o “Simular Aposentadoria”. Ele lê o seu CNIS (o extrato de contribuições) e mostra em que data cada regra fecha para você.</p>
<h2 id="ex">Exemplos com valores comuns</h2><div id="examples">''' + table(BR_HEAD, ex_rows(BRX, brl)) + '''</div>
<p class="note">Calculado com a fórmula desta calculadora: patrimônio necessário = renda anual ÷ taxa de retirada; o saldo rende todo mês e recebe o aporte. “Anos até lá” arredondado para uma casa decimal.</p>
<p>Repare em três coisas na tabela. Trocar 4% por 3,5% de retirada pede R$ 214 mil a mais e dois anos extras. Cair de 5% para 3% de rentabilidade real custa quase quatro anos. E subir o aporte de R$ 2.000 para R$ 3.000 adianta a meta em cerca de 3 anos e 9 meses. Na prática, o aporte é o botão que você controla de verdade.</p>
<h2 id="how">Como a calculadora chega no número</h2>
<p>Pegue o exemplo da segunda linha. Você quer R$ 3.000 por mês além do INSS, que dá R$ 36.000 por ano. Dividindo por 4%: R$ 36.000 ÷ 0,04 = <b>R$ 900.000</b>. Esse é o patrimônio que, em tese, paga essa renda por uns 30 anos.</p>
<p>Depois a calculadora simula mês a mês. Os R$ 100.000 de hoje rendem 5% ao ano divididos por 12, e no fim de cada mês entram mais R$ 2.000. Ela repete isso até o saldo passar de R$ 900 mil. No caso, leva 209 meses, cerca de 17,4 anos.</p>
<p><b>Regra dos 4%</b> é uma regra de bolso vinda de estudos com a bolsa americana: tirar 4% do patrimônio no primeiro ano e depois corrigir esse valor pela inflação. Não é garantia. Para quem vai se aposentar cedo, aos 50 e poucos, a renda pode precisar durar 40 anos, e 3% a 3,5% é mais prudente.</p>
<p><b>Rentabilidade real</b> é o que sobra do rendimento depois da inflação. Use esse número no campo, e não o rendimento “bruto” do extrato. Assim todo o resultado sai em reais de hoje, e a renda de R$ 3.000 continua comprando o mesmo que R$ 3.000 compram agora.</p>
<h3>Selic, IPCA e o juro real de hoje</h3>
<p>Em 4 de novembro de 2026 o Copom manteve a Selic em 13,75% ao ano. O IPCA de outubro foi de 0,14% no mês e 4,63% em 12 meses, segundo o IBGE. Descontando uma da outra, (1,1375 ÷ 1,0463) − 1, o juro real de curto prazo fica perto de 8,7% ao ano antes do imposto. É um número alto para padrões internacionais, mas ele muda bastante de um ano para outro. Para planejar 20 ou 30 anos, 4% a 6% reais na calculadora é um chute mais honesto.</p>
<h2 id="ir">PGBL, VGBL e o Imposto de Renda</h2>
<p>A previdência privada tem dois tipos de plano, e a diferença está no imposto. No <b>PGBL</b> você abate as contribuições da base do IR, até 12% da sua renda bruta tributável, se fizer a declaração completa. No resgate, o imposto incide sobre tudo. No <b>VGBL</b> não há dedução, mas o IR incide só sobre o rendimento. Quem usa a declaração simplificada, ou já passou dos 12%, costuma ficar com o VGBL.</p>
<p>Exemplo do abatimento: renda tributável de R$ 120.000 no ano permite colocar até R$ 14.400 no PGBL e tirar esse valor da base do imposto.</p>
<p>Na hora de sair do plano, você escolhe entre duas tabelas. Pela Lei 14.803/2024, essa escolha pode ser feita até o primeiro resgate ou o início da renda.</p>
''' + table(['Tempo de cada aporte no plano', 'Alíquota na tabela regressiva'], [
    ['até 2 anos', '35%'], ['de 2 a 4 anos', '30%'], ['de 4 a 6 anos', '25%'],
    ['de 6 a 8 anos', '20%'], ['de 8 a 10 anos', '15%'], ['mais de 10 anos', '10%']]) + '''
<p>A <b>regressiva</b> é definitiva: o imposto retido não entra no ajuste anual. A <b>progressiva</b> segue a tabela mensal do IR, que vai de isento a 27,5%. No resgate antecipado há uma retenção de 15% na fonte, acertada na declaração do ano seguinte.</p>
<p>A progressiva ficou mais interessante em 2026. Com a Lei 15.270/2025, quem tem renda tributável de até R$ 5.000 por mês passou a ter imposto zero, e a redução vai diminuindo até sumir em R$ 7.350. Quem tem mais de 65 anos ainda tem R$ 1.903,98 por mês de aposentadoria isenta. Para uma renda complementar pequena, somada a um INSS modesto, a progressiva pode sair mais barata que os 10% da regressiva. Para quem vai sacar valores grandes de uma vez, a regressiva com mais de 10 anos de plano costuma ganhar.</p>
<p>Exemplo de resgate: R$ 100.000 de um PGBL com mais de 10 anos na regressiva pagam R$ 10.000 de IR. Num VGBL em que R$ 40.000 desse saldo são rendimento, os mesmos 10% dão R$ 4.000.</p>
<h2 id="renda">Tesouro RendA+ e outras formas de fazer a renda</h2>
<p>O Tesouro RendA+ é um título público feito para aposentadoria. Você compra até a data escolhida e, a partir dela, recebe 240 parcelas mensais, ou seja, 20 anos de renda, corrigidas pela inflação. O imposto incide só sobre o ganho de cada parcela, na tabela da renda fixa, que cai de 22,5% para 15% depois de 720 dias.</p>
<p>A diferença para a regra dos 4% é o prazo. O RendA+ esgota o dinheiro em 20 anos; a regra dos 4% tenta manter o patrimônio vivo por 30 anos ou mais. Se você vai parar aos 65 e quer uma renda certa até os 85, o título resolve bem. Se pensa em parar antes, ou quer deixar herança, a conta desta página faz mais sentido.</p>
<h2 id="ese">E se eu mudar só uma coisa?</h2>
<p>Usando a meta de R$ 900.000 (R$ 3.000 por mês a 4%) e 5% reais:</p>
''' + table(['Situação', 'Anos até a meta'], [
    ['R$ 100.000 hoje e R$ 2.000 por mês', y1(years(36000, 4, 100000, 2000, 5)[1])],
    ['R$ 100.000 hoje e só R$ 1.000 por mês', y1(years(36000, 4, 100000, 1000, 5)[1])],
    ['R$ 100.000 hoje e R$ 3.000 por mês', y1(years(36000, 4, 100000, 3000, 5)[1])],
    ['Nada guardado e R$ 2.000 por mês', y1(years(36000, 4, 0, 2000, 5)[1])]]) + '''
<p>Ter R$ 100 mil guardado vale quase 4 anos de vantagem sobre quem começa do zero com o mesmo aporte. Cortar o aporte pela metade, de R$ 2.000 para R$ 1.000, atrasa a meta em quase 7 anos. É o argumento mais forte para começar cedo, mesmo com pouco.</p>
<h2 id="dicas">Erros que mais vemos</h2>
<ul><li><b>Pedir a renda total.</b> Se você quer viver com R$ 8.000 e o INSS vai pagar R$ 3.600, coloque R$ 4.400 × 12 = R$ 52.800 por ano. A meta cai de R$ 2,4 milhões para R$ 1,32 milhão.</li>
<li><b>Usar o rendimento nominal.</b> Um CDB a 13% com inflação de 4,6% rende cerca de 8% reais, e menos depois do IR. Pôr 13% no campo infla o resultado.</li>
<li><b>Esquecer o imposto na retirada.</b> Os 4% saem antes do IR. Se o dinheiro estiver num PGBL, reserve a alíquota da tabela escolhida.</li>
<li><b>Ignorar o tempo de contribuição.</b> Cada ano a mais no INSS soma 2% da média ao benefício. Às vezes trabalhar mais um ano rende mais do que um ano inteiro de aportes.</li>
<li><b>Contar com o teto.</b> Pouca gente recebe R$ 8.475,55. A média de toda a vida desde 1994 costuma ficar bem abaixo do último salário.</li></ul>
'''

BR_FAQ = [
    ('Quanto preciso juntar para viver de renda?', 'Divida a renda anual que você quer, além do INSS, por 4%. R$ 3.000 por mês (R$ 36.000 por ano) pedem R$ 900.000. R$ 5.000 por mês pedem R$ 1,5 milhão. Com 3,5% de retirada, os R$ 5.000 pedem cerca de R$ 1,71 milhão.'),
    ('Qual a idade mínima para se aposentar pelo INSS em 2026?', 'Na regra permanente, 62 anos para mulheres e 65 para homens. Na transição por idade mínima progressiva, 59 anos e 6 meses (mulher) e 64 anos e 6 meses (homem) em 2026, com 30 e 35 anos de contribuição. Em 2027 essas idades sobem para 60 e 65.'),
    ('Quantos pontos preciso em 2026?', '93 pontos para mulheres e 103 para homens, somando idade e tempo de contribuição, com no mínimo 30 e 35 anos de contribuição. Em 2027 serão 94 e 104 pontos.'),
    ('Qual é o teto do INSS em 2026?', 'R$ 8.475,55 por mês. É o maior benefício pago e o maior salário sobre o qual se contribui. O piso, igual ao salário mínimo, é R$ 1.621,00.'),
    ('Como é calculado o valor da aposentadoria?', 'O INSS faz a média de todos os salários de contribuição desde julho de 1994 e paga 60% dela, mais 2 pontos percentuais por ano que passar de 15 anos (mulher) ou 20 anos (homem). Homem com 35 anos e média de R$ 4.000 recebe 90%, R$ 3.600.'),
    ('PGBL ou VGBL: qual escolher?', 'PGBL se você faz a declaração completa do IR e ainda não usou os 12% da renda bruta tributável; o imposto no resgate cai sobre tudo. VGBL se usa a declaração simplificada ou já passou desse limite; o imposto cai só sobre o rendimento.'),
    ('Tabela regressiva ou progressiva?', 'A regressiva começa em 35% e cai 5 pontos a cada 2 anos até 10% depois de 10 anos, de forma definitiva. A progressiva segue a tabela mensal do IR, de isento a 27,5%. Para renda complementar pequena, a progressiva pode ser mais barata, ainda mais com a isenção até R$ 5.000 por mês em 2026.'),
    ('Qual rentabilidade devo colocar na calculadora?', 'A real, já descontada a inflação. Hoje a Selic de 13,75% e o IPCA de 4,63% em 12 meses dão cerca de 8,7% reais no curto prazo, mas para 20 ou 30 anos é mais prudente usar 4% a 6%.'),
    ('O que é o Tesouro RendA+?', 'Um título do Tesouro Direto para aposentadoria. A partir da data escolhida, paga 240 parcelas mensais (20 anos) corrigidas pela inflação. O IR incide só sobre o ganho de cada parcela, com alíquota de 15% depois de 720 dias.'),
]

L['br'] = dict(P='/br/calculadora-aposentadoria.html', lang='pt', chk='7 de dezembro de 2026',
    title='Calculadora de aposentadoria 2026 – quanto juntar além do INSS?',
    desc='Calcule quanto juntar para complementar o INSS pela regra dos 4%. Com idade mínima e pontos de 2026, teto R$ 8.475,55, PGBL/VGBL e exemplos.',
    art=BR_ART, faq=BR_FAQ, s_faq='Perguntas frequentes',
    src='Fontes (conferidas em {chk}): <a href="https://www.gov.br/inss/pt-br/noticias/noticias/regras-de-transicao-mudam-os-requisitos-para-aposentadoria-em-2026" rel="nofollow">INSS – regras de 2026</a>; <a href="https://www.gov.br/inss/pt-br/noticias/inss-2027-conheca-as-novas-regras-para-se-aposentar" rel="nofollow">INSS – regras de 2027</a>; <a href="https://www.gov.br/inss/pt-br/direitos-e-deveres/aposentadorias/aposentadoria-programada" rel="nofollow">INSS – aposentadoria programada</a>; <a href="https://www.gov.br/inss/pt-br/noticias/noticias/confira-as-principais-mudancas-da-nova-previdencia" rel="nofollow">INSS – cálculo do benefício</a>; <a href="https://www.gov.br/inss/pt-br/direitos-e-deveres/inscricao-e-contribuicao/tabela-de-contribuicao-mensal" rel="nofollow">INSS – tabela de contribuição 2026 (teto e piso)</a>; <a href="https://www.bcb.gov.br/content/copom/atascopom/Copom282-not20261104282.pdf" rel="nofollow">Banco Central – ata da 282ª reunião do Copom</a>; <a href="https://ftp.ibge.gov.br/Precos_Indices_de_Precos_ao_Consumidor/INPC/Fasciculo_Indicadores_IBGE/ipca-inpc_202610caderno.pdf" rel="nofollow">IBGE – IPCA outubro 2026</a>; <a href="https://www.gov.br/receitafederal/pt-br/assuntos/meu-imposto-de-renda/tabelas/2026" rel="nofollow">Receita Federal – tributação de 2026</a>; <a href="https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/perguntas-frequentes/imposto-de-renda/dirpf/deducoes/despesa-de-previdencia-privada" rel="nofollow">Receita Federal – dedução de previdência privada</a>; <a href="https://www.gov.br/previdencia/pt-br/assuntos/previdencia-complementar/mais-informacoes/perguntas-frequentes-de-previdencia-complementar" rel="nofollow">Ministério da Previdência – tabelas regressiva e progressiva</a>; <a href="https://www.gov.br/previdencia/pt-br/noticias/2024/janeiro/lei-altera-momento-de-opcao-pelo-regime-de-tributacao-na-previdencia-complementar" rel="nofollow">Ministério da Previdência – Lei 14.803/2024</a>; <a href="https://www.gov.br/susep/pt-br/assuntos/meu-futuro-seguro/seguros-previdencia-e-capitalizacao/providencia-complementar-aberta/pgbl-vgbl" rel="nofollow">Susep – PGBL e VGBL</a>; <a href="https://www.tesourodireto.com.br/data/files/86/87/90/ED/EE85581048AB1358894D49A8/Tesouro%20RendA_.pdf" rel="nofollow">Tesouro Direto – Tesouro RendA+</a>. Exemplos calculados com a fórmula desta calculadora. Informação geral, não é recomendação de investimento.',
    by=[('Por', 'Calculadoras Hong Life'), ('Conferido em', '{chk}'), ('Fontes', 'INSS, Receita Federal, Banco Central, IBGE, Tesouro Nacional')],
    toc=[('form', 'Calculadora'), ('inss', 'Quanto o INSS paga'), ('ex', 'Exemplos'), ('how', 'Como funciona a conta'), ('ir', 'PGBL, VGBL e IR'),
         ('renda', 'Tesouro RendA+'), ('ese', 'E se…'), ('dicas', 'Erros comuns'), ('faq', 'Perguntas frequentes')], toct='Nesta página',
    sum='<b>Resposta rápida:</b> divida a renda anual que você quer além do INSS por 4%. Para <b>R$ 3.000 por mês</b> (R$ 36.000 por ano) a meta é <b>R$ 900.000</b>. Em 2026 o INSS exige 62 anos (mulher) ou 65 (homem) na regra permanente, ou 93/103 pontos na transição; o teto é R$ 8.475,55.')

# =================================================================== Italy
ITX = [('Integrazione di 500 € al mese', 6000, 4, 30000, 500, 4),
       ('Integrazione di 1.000 € al mese', 12000, 4, 30000, 500, 4),
       ('Integrazione di 1.500 € al mese', 18000, 4, 30000, 500, 4),
       ('1.000 € al mese, prelievo prudente 3,5%', 12000, 3.5, 30000, 500, 4),
       ('1.000 € al mese, versando 800 €', 12000, 4, 30000, 800, 4),
       ('1.000 € al mese, rendimento 2%', 12000, 4, 30000, 500, 2),
       ('1.000 € al mese partendo da zero', 12000, 4, 0, 500, 4),
       ('Valori predefiniti del calcolatore', 36000, 4, 45000, 900, 6)]
IT_HEAD = ['Esempio', 'Integrazione annua', 'Prelievo', 'Risparmi oggi', 'Versamento mensile', 'Rendimento', 'Capitale necessario', 'Anni']

IT_ART = '''<h2 id="calc">Il conto in due righe</h2>
<p>Facciamo un caso concreto. A Marco, 40 anni, a fine carriera mancheranno circa 1.000 euro al mese rispetto a quello che gli verserà l’INPS. In un anno fanno 12.000 euro. Con un prelievo del 4% gli serve un capitale di 12.000 ÷ 0,04 = <b>300.000 euro</b>.</p>
<p>Oggi Marco ha 30.000 euro e ne mette da parte 500 al mese. Se il portafoglio rende il 4% l’anno oltre l’inflazione, il calcolatore aggiunge ogni mese un dodicesimo del 4% e poi i 500 euro nuovi. Arriva a 300.000 euro dopo 276 mesi: 23 anni, giusto in tempo per i 63.</p>
<p>Il <b>tasso di prelievo</b> è la quota di capitale che ritiri il primo anno. Dal secondo anno in poi ritiri la stessa cifra adeguata all’inflazione. Il 4% viene da studi americani su orizzonti di circa 30 anni. Non è una promessa: chi smette prima, o vuole dormire tranquillo, usa il 3–3,5%.</p>
<h2 id="ex">Esempi con importi tipici</h2><div id="examples">''' + table(IT_HEAD, ex_rows(ITX, eur)) + '''</div>
<p class="note">Calcolati con la formula di questo calcolatore: capitale necessario = integrazione annua ÷ tasso di prelievo; i risparmi crescono ogni mese e ricevono il versamento. Anni arrotondati a un decimale.</p>
<p>Le righe più istruttive sono la quinta e la sesta. Passare da 500 a 800 euro al mese anticipa l’obiettivo di quasi sei anni. Un rendimento del 2% invece del 4% lo allontana di sette. Chi tiene tutto sul conto corrente sta di fatto scegliendo la riga peggiore.</p>
<h2 id="inps">Quando e quanto paga l’INPS</h2>
<p>Prima di calcolare l’integrazione bisogna sapere da quando arriva la pensione pubblica. I requisiti si adeguano alla speranza di vita e dal 2027 salgono di nuovo, dopo anni fermi. La circolare INPS n. 28 del 16 marzo 2026 ha fissato i valori per il biennio 2027–2028.</p>
''' + table(['Requisito', '2026', '2027', '2028'], [
    ['Pensione di vecchiaia: età', '67 anni', '67 anni e 1 mese', '67 anni e 3 mesi'],
    ['Pensione di vecchiaia: contributi', 'almeno 20 anni', 'almeno 20 anni', 'almeno 20 anni'],
    ['Vecchiaia contributiva (primo contributo dal 1996): alternativa', '71 anni con 5 anni di contributi effettivi', '—', '—'],
    ['Pensione anticipata uomini', '42 anni e 10 mesi di contributi', '42 anni e 11 mesi', '43 anni e 1 mese'],
    ['Pensione anticipata donne', '41 anni e 10 mesi di contributi', '41 anni e 11 mesi', '42 anni e 1 mese'],
    ['Assegno sociale', '546,24 € per 13 mensilità', '—', '—']]) + '''
<p>Qualche dettaglio che cambia i conti. La pensione anticipata non parte il giorno in cui maturi i contributi: c’è una <b>finestra</b> di 3 mesi, cioè un’attesa obbligatoria prima del primo assegno. Per la vecchiaia serve aver chiuso il rapporto di lavoro dipendente, mentre un’attività autonoma può continuare.</p>
<p>Chi ha il primo contributo dal 1° gennaio 1996 è nel sistema contributivo puro. Può andare in pensione di vecchiaia a 67 anni solo se l’assegno è almeno pari all’assegno sociale. Altrimenti deve aspettare i 71 anni, con almeno 5 anni di contributi effettivi.</p>
<p>Gli aumenti del 2027 e del 2028 non toccano chi svolge lavori usuranti, i notturni, gli addetti alla linea a catena e i lavoratori precoci impegnati in attività gravose, che restano a 41 anni di contributi.</p>
<p>L’<b>assegno sociale</b> non è una pensione: è un aiuto per chi ha più di 67 anni e redditi bassi. Nel 2026 vale 546,24 euro per 13 mensilità, cioè 7.101,12 euro l’anno, e spetta pieno solo a chi da solo ha redditi sotto quella soglia (14.202,24 euro per i coniugati, con importo ridotto oltre i 7.101,12). Se il tuo piano è “tanto qualcosa mi daranno”, quello è il pavimento.</p>
<p>Per l’importo della tua pensione futura la cifra giusta non la trovi qui: la dà l’estratto conto contributivo e il simulatore “La mia pensione futura” nell’area MyINPS. Prendi il valore netto mensile, sottrailo da quanto pensi di spendere, e il resto è l’integrazione da inserire nel calcolatore.</p>
<h2 id="fondo">Fondo pensione: deduzione e tasse nel 2026</h2>
<p>Il fondo pensione (o un PIP, il piano individuale delle assicurazioni) è lo strumento con il fisco più favorevole per costruire quel capitale. Con la legge di bilancio 2026 il limite di deducibilità dei contributi è salito da 5.164,57 a <b>5.300 euro</b> l’anno, valido per l’intero 2026. Nel limite rientrano anche i contributi del datore di lavoro, non il TFR.</p>
<p>Dedurre significa togliere i contributi dal reddito su cui paghi l’IRPEF. Il risparmio è uguale ai contributi moltiplicati per la tua aliquota più alta: ogni 100 euro versati ti restituiscono tanti euro quanti sono i punti di quella aliquota. È il motivo per cui il fondo conviene soprattutto a chi ha redditi medio-alti.</p>
''' + table(['Fase', 'Tassazione', 'Esempio'], [
    ['Rendimenti mentre accumuli', '20% (12,5% sulla parte da titoli di Stato)', 'Contro il 26% di un normale investimento finanziario.'],
    ['Pensione o capitale a fine carriera', '15%, meno 0,30 punti per ogni anno oltre il 15°, fino al 9%', '25 anni di iscrizione: 12%. 35 anni: 9%.'],
    ['Rendita a durata definita (almeno 5 anni, da luglio 2026)', '20%, meno 0,25 punti per anno oltre il 15°, fino al 15%', '25 anni di iscrizione: 17,5%.'],
    ['Anticipazione per prima casa o altre esigenze', '23%', 'Le anticipazioni per gravi spese sanitarie seguono il 15% riducibile.']]) + '''
<p>Un esempio numerico. Dopo 25 anni nel fondo, su 10.000 euro di prestazione tassabile paghi 1.200 euro; dopo 35 anni ne paghi 900. Sugli stessi 10.000 euro, un’anticipazione per la casa costerebbe 2.300 euro. Se puoi, lascia il fondo dov’è fino alla pensione.</p>
<h2 id="inflazione">Inflazione: perché usare il rendimento reale</h2>
<p>Secondo la stima preliminare ISTAT del 30 novembre 2026, a novembre i prezzi (indice NIC) sono cresciuti del 5,5% rispetto a un anno prima, e l’inflazione acquisita per il 2026 è del 3,3%. Con prezzi che salgono così, un rendimento del 6% “nominale” vuol dire appena mezzo punto di guadagno vero.</p>
<p>Per questo nel campo “Rendimento atteso” conviene inserire il rendimento <b>al netto dell’inflazione</b>. Così l’integrazione che vedi è in euro di oggi: 1.000 euro al mese tra vent’anni comprano quello che comprano 1.000 euro adesso. Per un portafoglio misto di azioni e obbligazioni, un 3–4% reale su orizzonti lunghi è un’ipotesi ragionevole; il 6% del calcolatore è ottimista.</p>
<h2 id="cosa">Cosa succede se cambi una sola cosa</h2>
<p>Obiettivo fisso: 300.000 euro (1.000 euro al mese al 4%), rendimento reale 4%.</p>
''' + table(['Situazione', 'Anni per arrivarci'], [
    ['30.000 € oggi e 500 € al mese', y1(years(12000, 4, 30000, 500, 4)[1])],
    ['30.000 € oggi e 800 € al mese', y1(years(12000, 4, 30000, 800, 4)[1])],
    ['Nessun risparmio e 500 € al mese', y1(years(12000, 4, 0, 500, 4)[1])],
    ['30.000 € oggi, 500 € al mese, ma integrazione di 2.000 €', y1(years(24000, 4, 30000, 500, 4)[1])]]) + '''
<p>Raddoppiare l’integrazione non raddoppia gli anni: li porta da 23 a quasi 36, perché nel frattempo l’interesse composto lavora di più. Ma 36 anni sono troppi per chi ne ha già 40. In quel caso le leve vere sono tre: versare di più, lavorare qualche anno in più per alzare la pensione INPS, oppure accettare un’integrazione più bassa.</p>
<h2 id="errori">Errori frequenti</h2>
<p>Il primo è inserire la spesa totale invece della sola differenza con la pensione. Se vivi con 2.200 euro al mese e l’INPS te ne darà 1.500, l’integrazione è di 700 euro: 8.400 euro l’anno, 210.000 euro di capitale. Non 660.000.</p>
<p>Il secondo è dimenticare le tasse sul prelievo. Il 4% è lordo: se il capitale sta in un conto titoli paghi il 26% sulle plusvalenze, se sta in un fondo pensione paghi dal 15% al 9% sulla parte dedotta.</p>
<p>Il terzo riguarda il TFR. Lasciato in azienda si rivaluta ogni anno con un tasso legato all’inflazione; versato nel fondo pensione segue i rendimenti della linea scelta. Conta, ma va inserito tra i “Risparmi attuali” solo per la parte che avrai davvero a disposizione.</p>
'''

IT_FAQ = [
    ('Quanto capitale serve per integrare la pensione?', 'Dividi l’integrazione annua per il tasso di prelievo. Con il 4%, 500 euro al mese (6.000 l’anno) richiedono 150.000 euro, 1.000 euro al mese 300.000 euro, 1.500 euro al mese 450.000 euro. Con un prelievo del 3,5% i 1.000 euro al mese salgono a circa 342.857 euro.'),
    ('A che età si va in pensione di vecchiaia nel 2026 e nel 2027?', 'Nel 2026 a 67 anni con almeno 20 anni di contributi. Nel 2027 l’età sale a 67 anni e 1 mese, nel 2028 a 67 anni e 3 mesi (circolare INPS n. 28 del 16 marzo 2026).'),
    ('Quanti contributi servono per la pensione anticipata?', 'Nel 2026 42 anni e 10 mesi per gli uomini e 41 anni e 10 mesi per le donne, a qualsiasi età, più una finestra di 3 mesi. Nel 2027 diventano 42 anni e 11 mesi e 41 anni e 11 mesi; nel 2028 43 anni e 1 mese e 42 anni e 1 mese.'),
    ('Quanto vale l’assegno sociale nel 2026?', '546,24 euro al mese per 13 mensilità, cioè 7.101,12 euro l’anno. Spetta dai 67 anni a chi ha redditi personali sotto 7.101,12 euro (14.202,24 euro con il coniuge, con importo ridotto).'),
    ('Quanto posso dedurre versando in un fondo pensione nel 2026?', 'Fino a 5.300 euro l’anno, contro i 5.164,57 euro degli anni precedenti. Nel limite rientrano i tuoi contributi e quelli del datore di lavoro, ma non il TFR.'),
    ('Quanto si paga di tasse sulla pensione integrativa?', 'Il 15% sulla parte di prestazione formata da contributi dedotti, ridotto di 0,30 punti per ogni anno di iscrizione oltre il quindicesimo, fino a un minimo del 9% dopo 35 anni. I rendimenti nella fase di accumulo sono tassati al 20% (12,5% per i titoli di Stato).'),
    ('Che rendimento devo inserire nel calcolatore?', 'Quello reale, cioè al netto dell’inflazione. A novembre 2026 l’inflazione ISTAT è al 5,5% annuo: un 6% nominale oggi vale circa mezzo punto reale. Per lunghi periodi un 3–4% reale è più prudente del 6% predefinito.'),
    ('Cos’è la regola del 4%?', 'Una regola pratica: il primo anno prelevi il 4% del capitale e poi la stessa cifra aggiornata all’inflazione. Negli studi storici il capitale è durato circa 30 anni nella maggior parte dei casi. Chi smette di lavorare prima dei 60 può usare il 3–3,5%.'),
    ('Conviene chiedere un’anticipazione dal fondo pensione?', 'Di solito no, se non serve davvero. Le anticipazioni per la prima casa o altre esigenze sono tassate al 23%, contro il 9–15% della prestazione finale. Restano utili per gravi spese sanitarie, che hanno la tassazione agevolata.'),
]

L['it'] = dict(P='/it/calcolo-capitale-pensione.html', lang='it', chk='7 dicembre 2026',
    title='Calcolo capitale per la pensione 2026: quanto serve per integrarla?',
    desc='Calcola il capitale per integrare la pensione con la regola del 4%. Età 2026–2028, pensione anticipata, assegno sociale, fondo pensione (5.300 €) ed esempi.',
    art=IT_ART, faq=IT_FAQ, s_faq='Domande frequenti',
    src='Fonti (verificate il {chk}): <a href="https://www.inps.it/it/it/dettaglio-scheda.it.schede-servizio-strumento.schede-servizi.pensione-di-vecchiaia.html" rel="nofollow">INPS – pensione di vecchiaia</a>; <a href="https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2026.03.pensioni-requisiti-aggiornati-per-il-2027-e-il-2028.html" rel="nofollow">INPS – requisiti 2027 e 2028 (circolare n. 28/2026)</a>; <a href="https://servizi2.inps.it/servizi/Bussola/VisualizzaDoc.aspx?sVirtualURL=%2FCircolari%2FCircolare+numero+11+del+29-01-2019.htm" rel="nofollow">INPS – circolare n. 11/2019 (pensione anticipata e finestra)</a>; <a href="https://www.inps.it/it/it/dettaglio-scheda.it.schede-servizio-strumento.schede-servizi.assegno-sociale-50184.assegno-sociale.html" rel="nofollow">INPS – assegno sociale</a>; <a href="https://lavoro.gov.it/previdenza-complementare/educazione-previdenziale/incentivazione-fiscale" rel="nofollow">Ministero del Lavoro – fisco della previdenza complementare</a>; <a href="https://www.istat.it/?p=142093" rel="nofollow">ISTAT – prezzi al consumo, novembre 2026 (provvisori)</a>. Esempi calcolati con la formula di questo calcolatore. Informazione generale, non consulenza finanziaria.',
    by=[('A cura di', 'Calcolatori Hong Life'), ('Verificato il', '{chk}'), ('Fonti', 'INPS, Ministero del Lavoro, ISTAT')],
    toc=[('form', 'Calcolatore'), ('calc', 'Il conto in due righe'), ('ex', 'Esempi'), ('inps', 'Requisiti INPS 2026–2028'), ('fondo', 'Fondo pensione e tasse'),
         ('inflazione', 'Inflazione'), ('cosa', 'Cosa cambia se…'), ('errori', 'Errori frequenti'), ('faq', 'Domande frequenti')], toct='In questa pagina',
    sum='<b>In breve:</b> dividi l’integrazione annua che ti serve per il 4%. Per <b>1.000 euro al mese</b> (12.000 l’anno) servono <b>300.000 euro</b>. La pensione di vecchiaia è a 67 anni nel 2026 e a 67 anni e 1 mese nel 2027; i contributi al fondo pensione sono deducibili fino a 5.300 euro l’anno dal 2026.')


def page(cc):
    d = L[cc]; chk = d['chk']
    art = (d['art'] + f'<h2 id="faq" style="margin-top:22px">{d["s_faq"]}</h2>' +
           ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in d['faq']) + f'<p class="note">{d["src"].format(chk=chk)}</p>')
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[d['P']] = d['sum']
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(d['P'], d['title'], d['desc'], art, d['faq'])
    add_top(out, [(a, b.format(chk=chk)) for a, b in d['by']], d['toc'], d['toct'], ('#examples', d['lang']))
    print(out)


if __name__ == '__main__':
    for cc in (sys.argv[1:] or L): page(cc)
