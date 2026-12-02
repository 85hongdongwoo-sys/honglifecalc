import sys,re,math; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/it/calcolo-inflazione.html'
CHK='2 dicembre 2026'
S='/tmp/hl_orig'+P
orig=open(S,encoding='utf-8').read()
form0=re.search(r'<form class="card" id="form".*?</form>',orig,re.S).group(0)
form=(form0.replace('<input id="A" inputmode="decimal" value="900"></label>','<input id="A" inputmode="decimal" value="1.000"><small>Un prezzo, uno stipendio o i tuoi risparmi.</small></label>')
      .replace('<input id="r" inputmode="decimal" value="1,6"></label>','<input id="r" inputmode="decimal" value="2"><small>2% = obiettivo della BCE. Media 2025: 1,5%. Novembre 2026: 5,5% (stima ISTAT).</small></label>'))
assert form!=form0 and 'value="2"' in form
calc='''function calc(){const A=num('A'),r=num('r')/100,y=Math.max(0,Math.round(num('y')));
 if(r<=-1)return big(O.fut,'—','Inserisci un tasso maggiore di −100%');
 const g=Math.pow(1+r,y),rows=[[O.pp,mf(A/g)],['Potere d\\'acquisto perso',mf(A-A/g),A>A/g?'neg':'']];
 if(r>0)rows.push(['Anni perché i prezzi raddoppino',nn(Math.log(2)/Math.log(1+r),1)]);
 const st=Math.max(1,Math.ceil(y/10)),t=[];for(let k=st;k<=y;k+=st)t.push(k);if(y&&t[t.length-1]!==y)t.push(y);
 return big(O.fut+' tra '+nn(y,0)+' anni',mf(A*g),O.cum+': '+pc(g-1,1))+kv(rows)+(t.length?tb(['Anno','Prezzo','Valore reale di '+mf(A)],t.map(k=>[nn(k,0),mf(A*Math.pow(1+r,k)),mf(A/Math.pow(1+r,k))])):'')}'''

def eur(x,d=2):
    s=f"{x:,.{d}f}".replace(',','X').replace('.',',').replace('X','.')
    return s+' €'
g=lambda r,y:(1+r/100)**y
EX=[
 ('Un prezzo di 1.000 € tra 10 anni, inflazione 2%','1.000 × 1,02¹⁰',eur(1000*g(2,10)),eur(1000/g(2,10))),
 ('Affitto di 800 € al mese tra 5 anni, inflazione 2%','800 × 1,02⁵',eur(800*g(2,5)),eur(800/g(2,5))),
 ('Spesa di 1.000 € tra 1 anno, inflazione 5,5%','1.000 × 1,055',eur(1000*g(5.5,1)),eur(1000/g(5.5,1))),
 ('10.000 € fermi sul conto per 10 anni, inflazione 2%','10.000 ÷ 1,02¹⁰',eur(10000*g(2,10)),eur(10000/g(2,10))),
]
for e in EX: print(e)
D2=round(math.log(2)/math.log(1.02),1); D55=round(math.log(2)/math.log(1.055),1)
print(D2,D55)
CUM=(1.019*1.081*1.057*1.010*1.015-1)*100
print(CUM)
IST=[['2020','−0,2%','−0,3%'],['2021','+1,9%','+1,9%'],['2022','+8,1%','+8,1%'],['2023','+5,7%','+5,4%'],['2024','+1,0%','+0,8%'],['2025','+1,5%','+1,4%']]
FAQ=[
("Quanto varranno 1.000 € tra 10 anni?","Con un'inflazione del 2% l'anno, tra 10 anni serviranno 1.218,99 € per comprare quello che oggi costa 1.000 €. Detto al contrario: 1.000 € tenuti fermi varranno come 820,35 € di oggi."),
("Qual è l'inflazione in Italia adesso?","Secondo la stima preliminare ISTAT del 30 novembre 2026, a novembre 2026 i prezzi al consumo (indice NIC) sono più alti del 5,5% rispetto a novembre 2025, come a ottobre. La spinta viene soprattutto dall'energia. L'inflazione di fondo, senza energia e alimentari freschi, è all'1,8%."),
("Quanto è stata l'inflazione nel 2025?","In media +1,5% secondo l'indice NIC dell'ISTAT (+1,0% nel 2024). L'indice FOI, senza tabacchi, è salito dell'1,4%."),
("Che tasso uso per calcolare il futuro?","Nessuno conosce l'inflazione futura. Il 2% è l'obiettivo di medio termine della BCE ed è una buona ipotesi di base. Per uno scenario prudente prova anche il 3% o il dato più recente dell'ISTAT."),
("In quanti anni raddoppiano i prezzi?","Al 2% l'anno servono circa "+f"{D2:.1f}".replace('.',',')+" anni. Al 5,5% ne bastano circa "+f"{D55:.1f}".replace('.',',')+". Una regola veloce: 72 diviso il tasso (72 ÷ 2 = 36 anni)."),
("Che differenza c'è tra NIC, FOI e IPCA?","Sono tre indici dei prezzi dell'ISTAT. Il NIC misura i prezzi per tutta la popolazione ed è quello citato nei giornali. Il FOI riguarda le famiglie di operai e impiegati e si usa per aggiornare affitti e assegni. L'IPCA segue regole comuni europee e serve a confrontare i Paesi dell'euro."),
("Perché il 2% per 10 anni fa più del 20%?","Perché l'inflazione si somma ogni anno anche sugli aumenti già avvenuti. 1,02 moltiplicato per sé stesso 10 volte fa 1,219, cioè +21,9%, non +20%."),
]
art='''<h2 id="dati">Inflazione in Italia: i dati ISTAT</h2>
<p>Prima i numeri: nel <b>2025</b> i prezzi sono saliti in media dell'<b>1,5%</b>. A <b>novembre 2026</b> la stima preliminare dice <b>+5,5%</b> su un anno prima.</p>
'''+table(['Anno','NIC, media annua','FOI senza tabacchi'],IST)+'''
'''+table(['Dato recente','Valore'],[
 ['Novembre 2026, NIC su novembre 2025 (stima preliminare)','+5,5%'],
 ['Novembre 2026, IPCA su novembre 2025 (stima preliminare)','+5,6%'],
 ['Novembre 2026, inflazione di fondo (senza energia e alimentari freschi)','+1,8%'],
 ['Inflazione acquisita per il 2026 (NIC)','+3,3%'],
 ['Obiettivo della BCE','2% a medio termine']])+'''
<p class="note">Messi in fila, i dati medi annui NIC dal 2021 al 2025 fanno circa +'''+f"{CUM:.0f}"+'''%: quello che nel 2020 costava 100 € nel 2025 costava in media circa '''+f"{100+CUM:.0f}"+''' €. <b>Inflazione acquisita</b> = la crescita media del 2026 se i prezzi restassero fermi fino a dicembre.</p>
<h2 id="esempi">Esempi con i numeri</h2>
<div id="examples">'''+table(['Caso','Calcolo','Prezzo futuro','Valore di oggi'],[list(e) for e in EX])+'''</div>
<p class="note">"Valore di oggi" = quanto varrà quella cifra dopo quegli anni, misurata in soldi di oggi. Calcolati con la formula di questo calcolatore, arrotondati al centesimo.</p>
<h2 id="come">Come funziona, in parole semplici</h2>
<p><b>Inflazione</b> = i prezzi in media salgono, quindi con gli stessi euro compri meno cose.</p>
<p><b>Esempio prima della formula:</b> un carrello da 100 € con inflazione al 2% costa 102 € dopo un anno. Il secondo anno il 2% si calcola su 102 €, quindi diventa 104,04 €. Così ogni anno.</p>
<ul><li><b>Prezzo futuro</b> = importo × (1 + inflazione)<sup>anni</sup>.</li>
<li><b>Valore reale</b> (potere d'acquisto) = importo ÷ (1 + inflazione)<sup>anni</sup>.</li>
<li>Il calcolo è annuale: ogni anno l'aumento si aggiunge a quello degli anni prima.</li></ul>
<h3>Errori comuni</h3>
<ul><li><b>Moltiplicare tasso × anni.</b> 2% per 10 anni non è +20% ma +21,9%.</li>
<li><b>Confondere prezzo futuro e valore reale.</b> Il primo dice quanto costerà una cosa. Il secondo dice quanto varranno i tuoi soldi fermi.</li>
<li><b>Usare un mese come se fosse un anno.</b> Il +5,5% di novembre 2026 è il confronto con novembre 2025. Non vuol dire che i prezzi saliranno del 5,5% ogni anno.</li>
<li><b>Dimenticare che i risparmi devono rendere di più.</b> Un conto all'1% netto con inflazione al 2% fa perdere circa l'1% l'anno in potere d'acquisto.</li></ul>
<h2 id="faq" style="margin-top:22px">Domande frequenti</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Fonti (verificate il '''+CHK+'''): <a href="https://www.istat.it/comunicato-stampa/prezzi-al-consumo-dati-provvisori-novembre-2026/" rel="nofollow">ISTAT – Prezzi al consumo, dati provvisori novembre 2026</a>; <a href="https://www.istat.it/comunicato-stampa/prezzi-al-consumo-dicembre-2025/" rel="nofollow">ISTAT – Prezzi al consumo dicembre 2025 (medie 2025 e 2024)</a>; <a href="https://www.istat.it/comunicato-stampa/prezzi-al-consumo-dicembre-2023-2/" rel="nofollow">ISTAT – dicembre 2023 (medie 2023 e 2022)</a>; <a href="https://www.istat.it/comunicato-stampa/prezzi-al-consumo-dicembre-2021/" rel="nofollow">ISTAT – dicembre 2021 (medie 2021 e 2020)</a>; <a href="https://www.ecb.europa.eu/mopo/strategy/strategy-review/ecb.strategyreview202506_strategy_statement.it.html" rel="nofollow">BCE – Dichiarazione sulla strategia di politica monetaria</a>. Gli esempi usano la formula di questo calcolatore.</p>'''
out=build(P,'Calcolo inflazione 2026 – prezzo futuro e potere d’acquisto (dati ISTAT)',
 'Calcola quanto costerà una cifra tra X anni e quanto perdono valore i tuoi risparmi. Dati ISTAT: inflazione 2025 +1,5%, novembre 2026 +5,5%. Esempi.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Autore','Calcolatori Hong Life'),('Verificato','2 dic 2026'),('Fonti','ISTAT, BCE')],
 [('form','Calcolatore'),('dati','Dati ISTAT'),('esempi','Esempi'),('come','Come funziona'),('faq','Domande')],'In questa pagina',('#examples','it'))
print(out)
