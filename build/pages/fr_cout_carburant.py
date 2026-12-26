import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/fr/calcul-cout-carburant.html'
D='29 novembre 2026'
form='''<form class="card" id="form" onsubmit="return false"><h2>Vos données</h2><label class="f"><span>Distance (km)</span><input id="dist" inputmode="decimal" value="500"></label><label class="f"><span>Trajet</span><select id="ar"><option value="1" selected>Aller simple</option><option value="2">Aller-retour (distance × 2)</option></select></label><label class="f"><span>Consommation (L/100 km)</span><input id="cons" inputmode="decimal" value="6,5"><small>Regardez l’ordinateur de bord ou faites un plein à plein (voir plus bas).</small></label><label class="f"><span>Prix du litre (€)</span><input id="fp" inputmode="decimal" value="2,098"><small>Moyenne nationale du gazole, semaine du 20 novembre 2026. SP95 : 2,002 €. GPLc : 1,058 €.</small></label><label class="f"><span>Nombre de personnes</span><input id="ppl" inputmode="decimal" value="2"></label></form>'''
calc='''function calc(){const k=num('dist')*(+$('ar').value||1),v=k*num('cons')/100,c=v*num('fp'),p=Math.max(1,Math.round(num('ppl')));
 if(k<=0||num('cons')<=0)return big(O.cost,'—','Saisissez une distance et une consommation');
 return big(O.cost,mf2(c),O.pp+' ('+p+') : '+mf2(c/p))+kv([[O.vol,nn(v,1)+' '+O.lit],['Distance totale',nn(k,0)+' km'],['Coût pour 100 km',mf(c/k*100,2)],['Coût par km',mf(c/k,3)]])+'<p class="note">Carburant seulement : péages, usure et assurance ne sont pas comptés.</p>'}'''
def run(km,cons,px): v=km*cons/100; return v, v*px
f2=lambda x,d=2:f"{x:,.{d}f}".replace(',',' ').replace('.',',')
cases=[('100 km en ville, essence','100',6.0,2.002,1),('500 km sur autoroute, gazole','500',6.5,2.098,2),
       ('1 000 km de vacances, gazole','1000',5.5,2.098,4),('800 km au GPL','800',9.0,1.058,1),
       ('Domicile-travail 20 km × 2 × 220 jours, essence','8800',6.5,2.002,1)]
rows=[]
for lab,km,c,px,ppl in cases:
    v,cost=run(float(km),c,px); print(lab,v,cost,cost/ppl)
    rows.append([lab,f2(c,1)+' L/100 km',f2(px,3)+' €',f2(v,1)+' L',f2(cost)+' €',f2(cost/ppl)+' €' if ppl>1 else '—'])
ex='<div id="examples">'+table(['Trajet','Consommation','Prix du litre','Carburant','Coût total','Par personne'],rows)+'</div>'
bk=8800*0.357+1395; print('bareme',bk)
prix=table(['Carburant','Prix moyen TTC (semaine du 20 novembre 2026)','Pour 50 litres'],[
 ['Gazole','2,098 € / litre','104,92 €'],['SP95 (E5)','2,002 € / litre','100,10 €'],['GPLc','1,058 € / litre','52,88 €']])
FAQ=[
("Comment calculer le coût d’un trajet en carburant ?","Multipliez la distance par la consommation, divisez par 100, puis multipliez par le prix du litre. Exemple : 500 km × 6,5 L ÷ 100 = 32,5 litres ; 32,5 × 2,098 € = 68,19 €."),
("Combien coûte 100 km en voiture ?","Cela dépend de la consommation et du carburant. Avec 6 litres aux 100 km et le SP95 à 2,002 €, 100 km coûtent 12,01 €. Avec 6,5 litres de gazole à 2,098 €, c’est 13,64 €."),
("Combien coûte un trajet de 1 000 km ?","Avec une voiture diesel qui consomme 5,5 L/100 km et le gazole à 2,098 €, il faut 55 litres, soit 115,39 €. À quatre, cela fait 28,85 € par personne."),
("Où trouver le prix du carburant près de chez moi ?","Notre <a href='/fr/carburant-moins-cher-autour-de-moi.html'>carte du carburant moins cher</a> affiche les prix station par station. Mettez ensuite ce prix dans le calculateur."),
("Comment connaître la vraie consommation de ma voiture ?","Faites le plein à ras, notez le kilométrage, roulez, puis refaites le plein à ras. Consommation = litres remis ÷ kilomètres parcourus × 100. Exemple : 31 litres pour 480 km = 6,5 L/100 km."),
("Comment partager les frais d’essence en covoiturage ?","Divisez le coût du carburant (et des péages) par le nombre de personnes dans la voiture, conducteur compris. Le calculateur donne directement la part par personne.")]
art='''<h2 id="prix">Prix moyens du carburant en France</h2>
'''+prix+'''
<p class="note">Moyennes nationales hebdomadaires publiées par le ministère de la Transition écologique (en centimes par litre, ici arrondies au millième d’euro). Le prix varie selon la station : vérifiez celui de votre station avant un long trajet.</p>
<h2 id="exemples">Exemples de calcul</h2>
'''+ex+'''
<p class="note">Calculés avec la formule de cet outil. Les consommations sont des exemples.</p>
<h2 id="formule">La formule, simplement</h2>
<p><b>Exemple d’abord :</b> vous faites 500 km avec une voiture qui consomme 6,5 litres aux 100 km. Il faut 500 × 6,5 ÷ 100 = <b>32,5 litres</b>. Au prix de 2,098 € le litre, cela coûte 32,5 × 2,098 = <b>68,19 €</b>. À deux, 34,09 € chacun.</p>
<ul><li><b>Litres</b> = distance (km) × consommation (L/100 km) ÷ 100.</li>
<li><b>Coût</b> = litres × prix du litre.</li>
<li><b>L/100 km</b> veut dire : combien de litres la voiture utilise pour faire 100 kilomètres. Plus le nombre est petit, moins vous dépensez.</li></ul>
<h3>Coût réel et barème kilométrique : quelle différence ?</h3>
<p>Ce calculateur compte <b>seulement le carburant</b>. Le barème kilométrique des impôts compte aussi l’usure, l’entretien, l’assurance et la dépréciation de la voiture. Exemple pour une voiture de 5 CV qui fait 8 800 km par an : le barème 2026 (revenus 2025) donne 8 800 × 0,357 + 1 395 = <b>4 536,60 €</b>, alors que le carburant seul coûte environ 1 145 €. Le barème sert si vous déclarez vos frais réels aux impôts.</p>
<h2 id="conseils">Conseils pour dépenser moins</h2>
<ul><li><b>Comparez les stations.</b> Les prix changent d’une station à l’autre, souvent de plusieurs centimes par litre. Sur un plein de 50 litres, 10 centimes d’écart = 5 €.</li>
<li><b>Roulez plus doucement sur autoroute.</b> À vitesse plus élevée, la consommation monte nettement.</li>
<li><b>Vérifiez la pression des pneus</b> une fois par mois : des pneus sous-gonflés font consommer plus.</li>
<li><b>Allégez la voiture</b> : un coffre de toit vide ou des charges inutiles augmentent la consommation.</li>
<li><b>Ajoutez les péages</b> pour connaître le vrai prix d’un trajet sur autoroute : ils ne sont pas inclus ici.</li></ul>
<h2 id="faq" style="margin-top:22px">Questions fréquentes</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+f'''
<p class="note">Sources (consultées le {D}) : <a href="https://www.ecologie.gouv.fr/politiques-publiques/prix-produits-petroliers" rel="nofollow">Ministère de la Transition écologique – Prix des produits pétroliers</a> (<a href="https://www.ecologie.gouv.fr/sites/default/files/documents/NPG-2026.11.20.pdf" rel="nofollow">note hebdomadaire du 20 novembre 2026</a>) ; <a href="https://www.impots.gouv.fr/sites/default/files/media/3_Documentation/depliants/nid_4002_gp_120.pdf" rel="nofollow">impots.gouv.fr – Barème kilométrique 2026 (revenus 2025)</a>. Estimation indicative.</p>'''
out=build(P,'Calcul du coût de carburant 2026 – prix d’un trajet en essence ou gazole',
 'Calculez le coût d’un trajet en carburant : litres, prix total, coût aux 100 km et part par personne, avec les prix moyens du gazole et du SP95 (novembre 2026).',art,FAQ,form=form,calc=calc)
add_top(out,[('Par','Hong Life Calculators'),('Vérifié le',D),('Sources','Ministère de la Transition écologique, impots.gouv.fr')],
 [('form','Calculateur'),('prix','Prix moyens'),('exemples','Exemples'),('formule','La formule'),('conseils','Conseils'),('faq','Questions fréquentes')],'Sur cette page',('#examples','fr'))
print(out)
