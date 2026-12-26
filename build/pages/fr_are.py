import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/fr/allocation-chomage.html'

form='''<form class="card" id="form" onsubmit="return false"><h2>Vos données</h2><label class="f"><span>Salaire brut mensuel moyen (€)</span><input id="s" inputmode="decimal" value="2800"><small>Moyenne des 24 derniers mois, primes comprises.</small></label><label class="f"><span>Âge à la fin du contrat</span><input id="a" inputmode="decimal" value="40"></label><label class="f"><span>Mois travaillés sur les 24 derniers mois</span><input id="w" inputmode="decimal" value="24"><small>À 55 ans ou plus, on regarde les 36 derniers mois.</small></label><label class="f"><span>Fin du contrat</span><select id="rc"><option value="n">Licenciement, fin de CDD, démission légitime…</option><option value="r">Rupture conventionnelle individuelle (depuis le 1er septembre 2026)</option></select></label><label class="f"><span>Première demande de chômage depuis 20 ans ?</span><select id="pe"><option value="n">Non</option><option value="o">Oui (primo-entrant)</option></select></label></form>'''

calc='''function calc(){const sjr=num('s')*12/365,a=num('a'),w=num('w'),rc=$('rc').value==='r',pe=$('pe').value==='o',need=pe?5:6;
 if(w<need)return big('Pas de droit estimé','—','Il faut au moins '+need+' mois travaillés ('+(pe?'108 jours ou 758 h':'130 jours ou 910 h')+')');
 let aj=Math.max(.404*sjr+13.18,.57*sjr,32.13);aj=Math.min(aj,.75*sjr);
 const deg=a<55&&sjr>162.40?Math.max(92.57,aj*.7):aj,mx=a<55?(rc?456:548):a<57?(rc?624:685):(rc?624:822),dur=Math.min(mx,Math.max(182,Math.round(w*30.42*.75)));
 const ret=Math.min(.03*sjr,Math.max(0,aj-32.13)),csg=aj>61.55?Math.min(.067*.9825*aj,Math.max(0,aj-ret-61.55)):0,net=aj-ret-csg;
 return big('ARE brute par mois (30 jours)',eur(aj*30,0),eur2(aj)+' brut par jour')+kv([['Salaire journalier de référence (SJR)',eur2(sjr)],['Net estimé par mois',eur(net*30,0),'t'],['À partir du 7e mois (dégressivité)',deg<aj?eur(deg*30,0)+' brut par mois':'pas de baisse'],['Durée d’indemnisation estimée',dur+' jours (≈ '+(dur/30.42).toLocaleString('fr-FR',{maximumFractionDigits:1})+' mois)'],['Durée maximale à votre âge',mx+' jours']])+'<p class="note">Net estimé avec la CSG à taux plein (6,2 %), la CRDS (0,5 %) et 3 % du SJR pour la retraite complémentaire. France Travail calcule le montant exact.</p>'}'''

def are(s,a,w,rc=False):
    sjr=s*12/365; aj=max(.404*sjr+13.18,.57*sjr,32.13); aj=min(aj,.75*sjr)
    deg=max(92.57,aj*.7) if (a<55 and sjr>162.40) else aj
    mx=(456 if rc else 548) if a<55 else ((624 if rc else 685) if a<57 else (624 if rc else 822))
    dur=min(mx,max(182,round(w*30.42*.75)))
    ret=min(.03*sjr,max(0,aj-32.13)); csg=min(.067*.9825*aj,max(0,aj-ret-61.55)) if aj>61.55 else 0
    return sjr,aj,deg,dur,aj-ret-csg
def e(x,d=0): return f"{x:,.{d}f}".replace(',',' ').replace('.',',')+' €'
ex=[]
for s,a,w,rc in [(1800,30,24,0),(2500,40,24,0),(3500,45,18,0),(5000,40,24,0),(6000,57,36,0),(3000,40,24,1)]:
    sjr,aj,deg,dur,net=are(s,a,w,rc)
    ex.append([e(s)+(' (rupture conv.)' if rc else ''),f"{a} ans, {w} mois",e(aj*30),e(net*30),e(deg*30) if deg<aj else 'pas de baisse',f"{dur} jours"])
print(ex)

fig=[['Partie fixe','13,18 € par jour','avec 40,4 % du SJR'],
     ['Allocation minimale','32,13 € par jour','sauf si cela dépasse 75 % du SJR'],
     ['Dégressivité','−30 % à partir du 7e mois','moins de 55 ans, SJR au-dessus de 162,40 € (4 939,67 € par mois)'],
     ['Plancher après dégressivité','92,57 € par jour','2 777,10 € par mois'],
     ['Durée : coefficient','0,75 jour indemnisé par jour de la période','minimum 182 jours'],
     ['Durée maximale','548 jours (moins de 55 ans)','685 jours à 55–56 ans, 822 jours à 57 ans et plus'],
     ['Rupture conventionnelle individuelle','456 jours max. (moins de 55 ans)','624 jours à 55 ans et plus · contrats finis depuis le 1/09/2026'],
     ['Condition de travail','130 jours ou 910 heures (6 mois)','sur 24 mois, ou 36 mois à 55 ans et plus'],
     ['Primo-entrant','108 jours ou 758 heures (5 mois)','contrats finis depuis le 1/04/2026, sans chômage depuis 20 ans'],
     ['Délai d’attente','7 jours','plus les différés congés payés et indemnités'],
     ['Prélèvements','CSG 6,2 %, CRDS 0,5 %, retraite 3 % du SJR','pas de CSG/CRDS si l’allocation est sous environ 61 € par jour']]

FAQ=[
("Combien touche-t-on au chômage avec 2 800 € brut ?","Environ <b>1 574 € brut par mois</b> (52,47 € par jour), soit à peu près <b>1 491 € net</b>. Le calcul : 2 800 × 12 ÷ 365 = 92,05 € de salaire journalier ; 57 % de 92,05 € = 52,47 €."),
("Quel pourcentage du salaire touche-t-on au chômage ?","En général <b>57 % du salaire brut</b> pour un salaire moyen ou élevé. Pour les petits salaires, la formule 40,4 % + 13,18 € par jour donne un peu plus, jusqu’à 75 % du salaire."),
("Les allocations chômage ont-elles augmenté en juillet 2026 ?","Non. Le conseil d’administration de l’Unédic n’a pas trouvé de majorité le 30 juin 2026 : il n’y a pas eu de revalorisation au 1er juillet 2026. La partie fixe reste à 13,18 € et le minimum à 32,13 € par jour."),
("Combien de temps dure le chômage ?","0,75 jour d’indemnisation pour chaque jour de la période de référence, entre 182 jours et <b>548 jours (18 mois)</b> avant 55 ans. À 55–56 ans : 685 jours. À 57 ans et plus : 822 jours. Après une rupture conventionnelle individuelle signée pour un contrat fini depuis le 1er septembre 2026 : 456 jours avant 55 ans, 624 jours après."),
("Qu’est-ce que la dégressivité du chômage ?","C’est une baisse de 30 % à partir du 7e mois (183e jour). Elle touche seulement les moins de 55 ans qui avaient un salaire journalier de plus de 162,40 € (environ 4 940 € brut par mois). L’allocation ne descend jamais sous 92,57 € par jour."),
("Combien de mois faut-il travailler pour toucher le chômage ?","Au moins <b>6 mois</b> (130 jours ou 910 heures) sur les 24 derniers mois, ou les 36 derniers mois à 55 ans et plus. Depuis le 1er avril 2026, <b>5 mois</b> suffisent (108 jours ou 758 heures) si vous n’avez jamais touché le chômage ces 20 dernières années."),
("Quand arrive le premier paiement ?","Après un délai d’attente de 7 jours, plus d’éventuels différés : un pour les congés payés non pris (30 jours au plus) et un pour les indemnités de rupture au-dessus du minimum légal (150 jours au plus, 75 jours en cas de licenciement économique)."),
]

art='''<h2 id="chiffres">Les chiffres du chômage en vigueur (novembre 2026)</h2>
'''+table(['Règle','Montant','Précision'],fig)+'''
<h2 id="exemples">Exemples de montants</h2>
<p>Calculés avec la formule de ce simulateur. « Net estimé » : CSG à taux plein.</p>
<div id="examples">'''+table(['Salaire brut','Âge, mois travaillés','ARE brute / mois','Net estimé / mois','À partir du 7e mois','Durée'],ex)+'''</div>
<ul><li><b>1 800 € brut</b> : la formule 40,4 % + 13,18 € donne 37,09 € par jour, soit 1 113 € brut par mois.</li>
<li><b>5 000 € brut à 40 ans</b> : 2 811 € brut par mois au début, puis 2 777 € à partir du 7e mois (le plancher de 92,57 € par jour).</li>
<li><b>Rupture conventionnelle à 3 000 €</b> : même montant, mais 456 jours au lieu de 548.</li></ul>

<h2 id="calcul">Comment l’allocation est calculée, simplement</h2>
<p><b>Étape 1 – le salaire journalier de référence (SJR).</b> C’est votre salaire brut ramené à une journée. Exemple : 2 800 € × 12 mois ÷ 365 jours = 92,05 €.</p>
<p><b>Étape 2 – l’allocation par jour.</b> On prend le plus avantageux de deux calculs :</p>
<ul><li>40,4 % du SJR + 13,18 € → 37,19 + 13,18 = 50,37 €</li><li>57 % du SJR → <b>52,47 €</b> (c’est le plus élevé, on garde celui-là)</li></ul>
<p>L’allocation ne peut pas être sous 32,13 € par jour ni au-dessus de 75 % du SJR.</p>
<p><b>Étape 3 – par mois.</b> 52,47 € × 30 jours = 1 574 € brut. Un mois de 31 jours en donne un peu plus.</p>
<p><b>Étape 4 – le net.</b> On retire 3 % du SJR pour la retraite complémentaire, puis la CSG (6,2 %) et la CRDS (0,5 %) sur 98,25 % de l’allocation. Ces prélèvements ne peuvent pas faire passer l’allocation sous environ 61 € par jour.</p>

<h2 id="conseils">Conseils et erreurs fréquentes</h2>
<ul><li><b>Brut ≠ net</b> : les chiffres officiels sont toujours bruts. Dans nos exemples, le net est 5 à 12 % plus bas que le brut.</li>
<li><b>Rupture conventionnelle</b> : depuis le 1er septembre 2026, la durée maximale est plus courte. Tenez-en compte avant de signer.</li>
<li><b>Grosses indemnités de départ</b> : elles repoussent le premier paiement (différé spécifique, jusqu’à 150 jours).</li></ul>
<h2 id="faq" style="margin-top:22px">Questions fréquentes sur l’allocation chômage</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (vérifiées le 30 novembre 2026) : <a href="https://www.unedic.org/actualites/allocations-dassurance-chomage-pas-de-revalorisation-au-1er-juillet-2026" rel="nofollow">Unédic – pas de revalorisation au 1er juillet 2026</a> ; <a href="https://www.unedic.org/la-reglementation/fiches-thematiques/allocation-d-aide-au-retour-a-l-emploi-are" rel="nofollow">Unédic – fiche ARE</a> ; <a href="https://www.unedic.org/la-reglementation/fiches-thematiques/duree-dindemnisation" rel="nofollow">Unédic – durée d’indemnisation</a> ; <a href="https://www.unedic.org/actualites/assurance-chomage-une-condition-dacces-assouplie-pour-les-primo-entrants" rel="nofollow">Unédic – primo-entrants</a> ; <a href="https://www.unedic.org/actualites/assurance-chomage-ce-qui-change-le-1er-septembre-2026" rel="nofollow">Unédic – ce qui change le 1er septembre 2026</a> ; <a href="https://www.francetravail.fr/candidat/mes-droits-aux-aides-et-allocati/allocations-et-aides--les-repons/la-degressivite-des-allocations.html" rel="nofollow">France Travail – dégressivité</a>. Simulation indicative, calculée avec la formule de ce simulateur.</p>'''

out=build(P,'Simulation chômage 2026 : montant ARE brut et net, durée, dégressivité',
 'Calculez votre allocation chômage 2026 : 57 % du salaire ou 40,4 % + 13,18 € par jour, net estimé, durée (548 jours), dégressivité et rupture conventionnelle.',art,FAQ,form=form,calc=calc)
add_top(out,[('Par','Hong Life Calculators'),('Vérifié le','30 novembre 2026'),('Sources','Unédic, France Travail')],
 [('form','Simulateur'),('chiffres','Chiffres en vigueur'),('exemples','Exemples'),('calcul','Comment c’est calculé'),('conseils','Conseils'),('faq','Questions fréquentes')],'Sur cette page',('#examples','fr'))
print(out)
