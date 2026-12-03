import sys; sys.path.insert(0,'/home/claude/honglifecalc/build'); sys.path.insert(0,'/home/claude/honglifecalc/build/pages')
from enrich_lib import build, table, faq_html, add_top
import datetime as dt
from frdays_lib import count, fer
P='/fr/calcul-nombre-de-jours.html'
CHK='3 décembre 2026'
D=dt.date

form='''<form class="card" id="form" onsubmit="return false"><h2>Vos dates</h2><label class="f"><span>Date de début</span><input id="d1" type="date" value="2026-12-03"></label><label class="f"><span>Date de fin</span><input id="d2" type="date" value="2026-12-25"></label><label class="f"><span>Jours fériés à déduire</span><select id="reg"><option value="fr" selected>France (11 jours fériés légaux)</option><option value="am">Alsace-Moselle (+ Vendredi saint et 26 décembre)</option><option value="0">Ne pas déduire</option></select></label><label class="chk"><input type="checkbox" id="incl"> Compter aussi le jour de fin (inclus)</label></form>'''

calc='''function calc(){const p=s=>{const m=/^(\\d{4})-(\\d{2})-(\\d{2})$/.exec(s||'');return m?Date.UTC(+m[1],m[2]-1,+m[3]):NaN};
 let a=p($('d1').value),b=p($('d2').value);if(isNaN(a)||isNaN(b))return big(O.d,'—','Choisissez deux dates');
 const neg=b<a;if(neg){const t=a;a=b;b=t}
 const DAY=864e5,inc=$('incl').checked,r=$('reg').value,n=Math.round((b-a)/DAY)+(inc?1:0);
 const EA=y=>{const A=y%19,B=Math.floor(y/100),C=y%100,Dd=Math.floor(B/4),E=B%4,F=Math.floor((B+8)/25),G=Math.floor((B-F+1)/3),H=(19*A+B-Dd-G+15)%30,I=Math.floor(C/4),K=C%4,L=(32+2*E+2*I-H-K)%7,M=Math.floor((A+11*H+22*L)/451),mo=Math.floor((H+L-7*M+114)/31),da=(H+L-7*M+114)%31+1;return Date.UTC(y,mo-1,da)};
 const cache={},FE=y=>{if(cache[y])return cache[y];const E=EA(y),s=new Set([Date.UTC(y,0,1),E+DAY,Date.UTC(y,4,1),Date.UTC(y,4,8),E+39*DAY,E+50*DAY,Date.UTC(y,6,14),Date.UTC(y,7,15),Date.UTC(y,10,1),Date.UTC(y,10,11),Date.UTC(y,11,25)]);if(r==='am'){s.add(E-2*DAY);s.add(Date.UTC(y,11,26))}return cache[y]=s};
 let wd=0,wo=0,nf=0,we=0;const lst=[];
 for(let k=0;k<n&&k<40000;k++){const t=a+k*DAY,x=new Date(t),w=x.getUTCDay(),f=r!=='0'&&FE(x.getUTCFullYear()).has(t);if(f){nf++;if(lst.length<12)lst.push(x.toLocaleDateString('fr-FR',{timeZone:'UTC',day:'numeric',month:'short',year:'numeric'}))}
  if(w===0||w===6)we++;if(w>=1&&w<=5&&!f)wd++;if(w>=1&&w<=6&&!f)wo++}
 const rows=[['Jours ouvrés (lun.–ven.'+(r!=='0'?', hors fériés':'')+')',nn(wd,0),'t'],['Jours ouvrables (lun.–sam.'+(r!=='0'?', hors fériés':'')+')',nn(wo,0)],['Samedis et dimanches',nn(we,0)]];
 if(r!=='0')rows.push(['Jours fériés dans la période',nn(nf,0)+(lst.length?' ('+lst.join(', ')+(nf>lst.length?'…':'')+')':'')]);
 rows.push([O.m,nn(n/30.4375,1)],[O.y,nn(n/365.25,2)]);
 return big(O.d,(neg?'−':'')+nn(n,0),nn(Math.floor(n/7),0)+' semaine'+(Math.floor(n/7)>1?'s':'')+' et '+nn(n%7,0)+' jour'+(n%7>1?'s':'')+(inc?' · jour de fin inclus':' · jour de fin non compté'))+kv(rows)}'''

ex=[('Aujourd’hui → Noël',D(2026,12,3),D(2026,12,25),False),
    ('Aujourd’hui → 1er janvier 2027',D(2026,12,3),D(2027,1,1),False),
    ('Aujourd’hui → 1er juillet 2027',D(2026,12,3),D(2027,7,1),False),
    ('Année 2027 entière',D(2027,1,1),D(2027,12,31),True),
    ('Mai 2027 (1er au 31, inclus)',D(2027,5,1),D(2027,5,31),True)]
rows=[]
for lab,a,b,inc in ex:
    n,wd,wo,nf=count(a,b,inc)
    rows.append([lab,str(n),str(wd),str(wo),str(nf)])
print(rows)
y27=count(D(2027,1,1),D(2027,12,31),True); y26=count(D(2026,1,1),D(2026,12,31),True)
may=count(D(2027,5,1),D(2027,5,31),True)
f27=[['Jour de l’an','vendredi 1er janvier'],['Lundi de Pâques','lundi 29 mars'],['Fête du Travail','samedi 1er mai'],['Ascension','jeudi 6 mai'],['Victoire 1945','samedi 8 mai'],['Lundi de Pentecôte','lundi 17 mai'],['Fête nationale','mercredi 14 juillet'],['Assomption','dimanche 15 août'],['Toussaint','lundi 1er novembre'],['Armistice 1918','jeudi 11 novembre'],['Noël','samedi 25 décembre']]
# check weekdays of the list above
J=['lundi','mardi','mercredi','jeudi','vendredi','samedi','dimanche']
for (nm,txt),d in zip(f27,sorted(fer(2027))):
    assert txt.split()[0]==J[d.weekday()], (nm,txt,d)

FAQ=[
("Combien de jours entre deux dates ?","Choisissez la date de début et la date de fin : la calculatrice donne le nombre de jours, de semaines, de jours ouvrés et de jours ouvrables. Par défaut, le jour de fin n’est pas compté, comme pour un écart entre deux dates. Cochez « jour de fin inclus » pour compter les deux."),
("Combien de jours avant Noël ?","Du 3 décembre 2026 au 25 décembre 2026, il reste <b>22 jours</b>, dont 16 jours ouvrés."),
("Combien de jours ouvrés en 2027 ?",f"En France, 2027 compte <b>{y27[1]} jours ouvrés</b> (lundi au vendredi, hors jours fériés) et {y27[2]} jours ouvrables. Sans déduire les fériés, il y a 261 jours du lundi au vendredi. En 2026, il y en a {y26[1]}."),
("Quelle différence entre jours ouvrés et jours ouvrables ?","Les jours <b>ouvrables</b> sont tous les jours de la semaine sauf le jour de repos (en général le dimanche) et les jours fériés non travaillés : souvent du lundi au samedi. Les jours <b>ouvrés</b> sont les jours vraiment travaillés dans l’entreprise : souvent du lundi au vendredi."),
("Comment compter un délai en jours ?","En procédure civile, le jour de l’événement qui fait courir le délai ne compte pas (art. 641 du Code de procédure civile). Le délai finit le dernier jour à minuit. S’il tombe un samedi, un dimanche ou un jour férié, il est reporté au premier jour ouvrable suivant (art. 642)."),
("Quels sont les jours fériés en 2027 ?","Il y a 11 jours fériés légaux : 1er janvier, lundi de Pâques (29 mars), 1er mai, 8 mai, Ascension (6 mai), lundi de Pentecôte (17 mai), 14 juillet, 15 août, 1er novembre, 11 novembre et 25 décembre. En Alsace-Moselle s’ajoutent le 26 décembre et, dans certaines communes, le Vendredi saint (26 mars 2027)."),
]

art=f'''<h2 id="figures">Jours fériés en France en 2027</h2>
'''+table(['Jour férié','Date en 2027'],f27)+f'''
<p class="note">Liste fixée par l’article L3133-1 du Code du travail. En Alsace-Moselle, le 26 décembre est aussi férié, et le Vendredi saint dans les communes ayant un temple protestant ou une église mixte.</p>
<h2 id="ex">Exemples de calcul</h2>
<div id="examples">'''+table(['Période','Jours','Jours ouvrés','Jours ouvrables','Jours fériés dans la période'],rows)+f'''</div>
<ul><li><b>Du 3 au 25 décembre 2026</b> : 22 jours, soit 3 semaines et 1 jour. Le 25 n’est pas compté.</li>
<li><b>Année 2027</b> : {y27[1]} jours ouvrés. Plusieurs fériés tombent un samedi ou un dimanche (1er mai, 8 mai, 15 août, 25 décembre), ils ne retirent donc pas de jour ouvré.</li>
<li><b>Mai 2027</b> : {may[1]} jours ouvrés seulement. L’Ascension (jeudi 6) et le lundi de Pentecôte (17) tombent en semaine.</li></ul>
<p class="note">Calculs faits avec la formule de cette calculatrice, jours fériés de France métropolitaine.</p>
<h2 id="how">Comment la calculatrice compte</h2>
<p>Exemple : du lundi 1er au lundi 8 mars 2027. Il y a <b>7 jours</b> d’écart : on compte les « nuits » entre les deux dates, le jour de fin n’est pas compté. Si vous cochez « jour de fin inclus », on obtient 8 jours.</p>
<ul><li><b>Jours</b> = date de fin − date de début (+ 1 si le jour de fin est inclus).</li>
<li><b>Jours ouvrés</b> = jours du lundi au vendredi, moins les jours fériés qui tombent ces jours-là.</li>
<li><b>Jours ouvrables</b> = jours du lundi au samedi, moins les jours fériés qui tombent ces jours-là.</li>
<li><b>Mois</b> ≈ jours ÷ 30,4375 et <b>années</b> ≈ jours ÷ 365,25 (moyennes, années bissextiles comprises).</li></ul>
<p>Les fêtes mobiles (lundi de Pâques, Ascension, lundi de Pentecôte) sont calculées à partir de la date de Pâques de chaque année.</p>
<h2 id="tips">Erreurs fréquentes</h2>
<ul><li><b>Oublier le jour de fin</b> : pour une durée de location ou de séjour, on compte souvent les deux jours. Pour un délai, le jour de départ ne compte pas.</li>
<li><b>Confondre ouvrés et ouvrables</b> : le samedi est un jour ouvrable mais, dans la plupart des entreprises, pas un jour ouvré.</li>
<li><b>Les ponts ne sont pas fériés</b> : un pont (par exemple le vendredi après l’Ascension) dépend de l’employeur.</li>
<li><b>Un jour férié n’est pas toujours chômé</b> : selon l’entreprise ou la convention collective, on peut travailler un jour férié. Choisissez « Ne pas déduire » si besoin.</li></ul>
'''+faq_html(FAQ,'Questions fréquentes').replace('<h2 style="margin-top:22px">','<h2 id="faq" style="margin-top:22px">',1)+f'''
<p class="note">Sources (vérifiées le {CHK}) : <a href="https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072050/LEGISCTA000006178007/" rel="nofollow">Code du travail, art. L3133-1 (jours fériés)</a> ; <a href="https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006902635" rel="nofollow">Code du travail, art. L3134-13 (Alsace-Moselle)</a> ; <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F2405" rel="nofollow">Service-Public.fr – Jours fériés</a> ; <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F35697" rel="nofollow">Service-Public.fr – Jours ouvrables, ouvrés, francs, calendaires</a> ; <a href="https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006135898/" rel="nofollow">Code de procédure civile, art. 640 à 642</a>.</p>'''

out=build(P,'Calcul du nombre de jours entre deux dates 2026-2027 – jours ouvrés',
 'Calculez le nombre de jours entre deux dates : jours, semaines, jours ouvrés et ouvrables hors jours fériés (France, Alsace-Moselle). Jours fériés 2027 et exemples.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Par','Hong Life Calculators'),('Vérifié le',CHK),('Sources','Légifrance, Service-Public.fr')],
 [('form','Calculatrice'),('figures','Jours fériés 2027'),('ex','Exemples'),('how','Comment on compte'),('tips','Erreurs fréquentes'),('faq','Questions fréquentes')],'Sur cette page',('#examples','fr'))
print(out)
