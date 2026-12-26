import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
from datetime import date, timedelta as T
P='/it/pregnancy-due-date-calculator.html'
M=['gennaio','febbraio','marzo','aprile','maggio','giugno','luglio','agosto','settembre','ottobre','novembre','dicembre']
fd=lambda d:f'{d.day} {M[d.month-1]} {d.year}'
def dpp(l,c): a=c-28; return l+T(280+a), l+T(14+a)
EX=[]
for l,c in [(date(2026,3,1),28),(date(2026,3,1),32),(date(2026,6,15),28),(date(2026,9,10),26),(date(2026,11,20),30)]:
    due,con=dpp(l,c); EX.append([fd(l),f'{c} giorni','<b>'+fd(due)+'</b>',fd(con)])
assert dpp(date(2026,6,15),28)[0]==date(2027,3,22)
SET=[['Settimane 1–13','1º trimestre','Ecografia di datazione tra 11+0 e 13+6 settimane'],['Settimane 14–27','2º trimestre',''],['Settimane 28–40','3º trimestre',''],
['Settimane 37–42','parto a termine','Nel 2024 il 93,9% dei parti è avvenuto in questo periodo'],['Prima della 37ª settimana','parto pretermine','6,1% dei parti nel 2024']]
FAQ=[
("Come si calcola la data presunta del parto?","Si parte dal primo giorno dell’ultima mestruazione e si aggiungono 280 giorni, cioè 40 settimane. Se il ciclo dura più o meno di 28 giorni, il calcolatore sposta la data degli stessi giorni. Esempio: ultima mestruazione il 15 giugno 2026, ciclo di 28 giorni: data presunta il <b>22 marzo 2027</b>."),
("La data presunta del parto è precisa?","No, è una stima. Nel 2024 in Italia il 93,9% dei parti è avvenuto a termine, tra la 37ª e la 42ª settimana. Solo una piccola parte dei bambini nasce proprio nel giorno previsto."),
("L’ecografia può cambiare la data?","Sì. Le linee guida dell’Istituto Superiore di Sanità raccomandano di datare la gravidanza con l’ecografia del primo trimestre, misurando la lunghezza del feto (CRL), meglio tra 11+0 e 13+6 settimane. Se la data dell’ecografia è diversa, vale quella."),
("In che settimana di gravidanza sono?","Il calcolatore conta i giorni dal primo giorno dell’ultima mestruazione. Per esempio, se l’ultima mestruazione è iniziata il 15 giugno 2026, il 2 dicembre 2026 sei a 24 settimane e 2 giorni."),
("Quando inizia il congedo di maternità?","Di solito 2 mesi prima della data presunta del parto e dura fino a 3 mesi dopo. Con certificato medico puoi scegliere 1 mese prima e 4 dopo, oppure tutti i 5 mesi dopo il parto. L’INPS paga l’80% della retribuzione media giornaliera."),
("Cosa vuol dire 39+3?","Significa 39 settimane compiute e 3 giorni. È il modo in cui medici e ostetriche scrivono l’età della gravidanza.")]
art='''<h2 id="ex">Esempi di calcolo</h2>
<div id="examples">'''+table(['Ultima mestruazione','Durata del ciclo','Data presunta del parto','Concepimento (circa)'],EX)+'''</div>
<p class="note">Calcolato con la formula di questo calcolatore: 280 giorni + (durata del ciclo − 28 giorni).</p>
<h2 id="settimane">Settimane e trimestri</h2>
'''+table(['Periodo','Fase','Nota'],SET)+'''
<h2 id="come">Come funziona</h2>
<p><b>Prima l’esempio:</b> Giulia ha avuto l’ultima mestruazione il 15 giugno 2026. Il suo ciclo dura 28 giorni.</p>
<ol><li>15 giugno 2026 + 280 giorni = <b>22 marzo 2027</b>, la data presunta del parto.</li>
<li>Il concepimento è avvenuto circa 14 giorni dopo l’inizio della mestruazione: verso il 29 giugno 2026.</li>
<li>Il congedo di maternità può iniziare 2 mesi prima: dal 22 gennaio 2027.</li></ol>
<p>Se il ciclo è di 32 giorni, l’ovulazione arriva 4 giorni più tardi. Quindi anche la data presunta si sposta di 4 giorni.</p>
<ul><li><b>Data presunta del parto (DPP)</b>: il giorno in cui la gravidanza compie 40 settimane.</li>
<li><b>CRL</b>: la lunghezza del feto dalla testa al sedere, misurata con l’ecografia. Serve per datare la gravidanza.</li>
<li><b>Trimestre</b>: la gravidanza si divide in tre parti di circa tre mesi.</li></ul>
<h3>Errori frequenti</h3>
<ul><li><b>Usare l’ultimo giorno della mestruazione.</b> Serve il <b>primo</b> giorno.</li>
<li><b>Contare dal concepimento.</b> Le settimane di gravidanza si contano dall’ultima mestruazione, circa 2 settimane prima del concepimento.</li>
<li><b>Ignorare l’ecografia.</b> Se il ginecologo ti dà un’altra data dopo l’ecografia, usa quella.</li></ul>
<h2 id="faq" style="margin-top:22px">Domande frequenti</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Fonti (verificate il 2 dicembre 2026): <a href="https://www.epicentro.iss.it/materno/pdf/convegno-4-marzo-2026/SNLG_1_2026_Gravidanza-fisiologica%20Parte-3.pdf" rel="nofollow">Istituto Superiore di Sanità – Linea guida SNLG 1/2026 Gravidanza fisiologica, parte 3</a>; <a href="https://www.epicentro.iss.it/materno/cedap-2024" rel="nofollow">ISS EpiCentro – Rapporto CeDAP 2024</a>; <a href="https://www.inps.it/it/it/dettaglio-scheda.it.schede-servizio-strumento.schede-servizi.50586.indennit-per-congedo-di-maternit-e-di-paternit-alternativo-per-lavoratrici-e-lavoratori-dipendenti.html" rel="nofollow">INPS – Indennità per congedo di maternità</a>; D.Lgs. 151/2001. Questo calcolatore non sostituisce il parere del medico o dell’ostetrica.</p>'''
out=build(P,'Calcolo data presunta del parto 2026 – Settimane di gravidanza',
 'Calcola la data presunta del parto: primo giorno dell’ultima mestruazione + 280 giorni, corretto per il ciclo. Settimane, trimestre, congedo di maternità ed esempi.',
 art,FAQ)
add_top(out,[('A cura di','Hong Life Calcolatori'),('Verificato','2/12/2026'),('Fonti','ISS, INPS')],
 [('form','Calcolatore'),('ex','Esempi'),('settimane','Settimane e trimestri'),('come','Come funziona'),('faq','Domande frequenti')],'In questa pagina')
print(out)
