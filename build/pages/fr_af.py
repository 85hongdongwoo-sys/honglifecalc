import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/fr/allocations-familiales.html'

form='''<form class="card" id="form" onsubmit="return false"><h2>Vos données</h2><label class="f"><span>Enfants à charge de moins de 20 ans</span><input id="k" inputmode="decimal" value="2"></label><label class="f"><span>Revenus nets catégoriels du foyer en 2024 (€)</span><input id="r" inputmode="decimal" value="60000"><small>C’est le revenu de 2024 qui compte pour les droits de 2026. Il figure sur votre avis d’imposition 2025.</small></label><label class="f"><span>Enfants bénéficiant de la majoration pour âge</span><input id="mj" inputmode="decimal" value="0"><small>Enfants nés avant le 1er mars 2012 : dès 14 ans. Enfants nés depuis : à 18 ans. Jamais pour l’aîné d’une famille de 2 enfants.</small></label></form>'''

calc='''function calc(){const k=Math.round(num('k')),r=num('r');if(k<2)return big('Allocations familiales',eur(0),'versées à partir de 2 enfants');
 const B={2:[152.25,76.13,38.06],3:[347.32,173.66,86.83],4:[542.38,271.19,135.60],5:[737.45,368.72,184.37]},X=[195.07,97.53,48.77],M=[76.13,38.06,19.04],t1=79980+Math.max(0,k-2)*6664,t2=106604+Math.max(0,k-2)*6664,i=r<=t1?0:r<=t2?1:2,base=B[Math.min(k,5)][i]+Math.max(0,k-5)*X[i],mj=Math.max(0,Math.min(Math.round(num('mj')),k==2?1:k))*M[i],full=B[Math.min(k,5)][0]+Math.max(0,k-5)*X[0];
 return big('Allocations par mois',eur2(base+mj),['taux plein','montant divisé par 2','montant divisé par 4'][i])+kv([['Montant de base',eur2(base)],['Majoration pour âge',eur2(mj)],['Plafond 1 / 2 pour '+k+' enfants',eur(t1,0)+' / '+eur(t2,0)],['Par an',eur(12*(base+mj),0),'t']])+(r>t1&&r<=t1+12*full*0.5||r>t2&&r<=t2+12*full*0.25?'<p class="note">Vos revenus dépassent de peu un plafond : la CAF peut ajouter un complément dégressif, non compté ici.</p>':'')}'''

B={2:[152.25,76.13,38.06],3:[347.32,173.66,86.83],4:[542.38,271.19,135.60],5:[737.45,368.72,184.37]};X=[195.07,97.53,48.77];M=[76.13,38.06,19.04]
def af(k,r,mj=0):
    t1=79980+max(0,k-2)*6664; t2=106604+max(0,k-2)*6664
    i=0 if r<=t1 else 1 if r<=t2 else 2
    return B[min(k,5)][i]+max(0,k-5)*X[i]+mj*M[i], [1,.5,.25][i]
def e(x,d=2): return f"{x:,.{d}f}".replace(',',' ').replace('.',',')+' €'
ex=[]
for k,r,mj in [(2,60000,0),(2,90000,0),(2,120000,0),(3,60000,1),(3,100000,0),(4,95000,2)]:
    m,f=af(k,r,mj); ex.append([str(k),e(r,0),str(mj),{1:'plein',.5:'÷ 2',.25:'÷ 4'}[f],e(m),e(m*12,0)])
print(ex)

bar=[['2 enfants','152,25 €','76,13 €','38,06 €'],['3 enfants','347,32 €','173,66 €','86,83 €'],['4 enfants','542,38 €','271,19 €','135,60 €'],['5 enfants','737,45 €','368,72 €','184,37 €'],['Par enfant en plus','195,07 €','97,53 €','48,77 €'],['Majoration pour âge (par enfant)','76,13 €','38,06 €','19,04 €'],['Forfait à 20 ans (3 enfants et plus)','96,27 €','48,14 €','24,07 €']]
pl=[['2 enfants','79 980 €','106 604 €'],['3 enfants','86 644 €','113 268 €'],['4 enfants','93 308 €','119 932 €'],['5 enfants','99 972 €','126 596 €'],['Par enfant en plus','+ 6 664 €','+ 6 664 €']]

FAQ=[
("Combien touche-t-on d’allocations familiales avec 2 enfants ?","<b>152,25 € par mois</b> si les revenus 2024 du foyer ne dépassent pas 79 980 €. Entre 79 980 € et 106 604 € : 76,13 €. Au-delà : 38,06 €."),
("Combien pour 3 enfants en 2026 ?","<b>347,32 € par mois</b> au taux plein, si vos revenus 2024 ne dépassent pas 86 644 €. Puis 173,66 € jusqu’à 113 268 €, et 86,83 € au-delà."),
("Les allocations familiales ont-elles augmenté en 2026 ?","Oui, de 0,8 % au 1er avril 2026. La base de calcul (BMAF) est passée de 474,37 € à 478,16 €. Pour 2 enfants, l’allocation à taux plein est de 152,25 €."),
("À quel âge la majoration pour âge commence-t-elle ?","Cela dépend de la date de naissance. Pour un enfant né <b>avant le 1er mars 2012</b>, elle commence à 14 ans. Pour un enfant né <b>le 1er mars 2012 ou après</b>, elle commence à 18 ans (décret du 27 février 2026). Dans une famille de 2 enfants, l’aîné n’y a pas droit."),
("Quand les allocations familiales sont-elles versées ?","Le 5 de chaque mois, pour le mois précédent. Si le 5 tombe un samedi, le paiement est avancé au vendredi ; si c’est un dimanche, il est reporté au lundi. Prochain versement en 2026 : vendredi 4 décembre."),
("Jusqu’à quel âge touche-t-on les allocations familiales ?","Un enfant compte jusqu’à 20 ans, s’il ne gagne pas plus de 1 144,21 € net par mois (55 % du SMIC). Dans les familles de 3 enfants ou plus, un forfait de 96,27 € par mois peut être versé pendant un an après les 20 ans."),
("Quels revenus la CAF prend-elle en compte ?","Les revenus nets catégoriels de l’année N-2. Pour 2026, ce sont les revenus de 2024 de tout le foyer."),
]

art='''<h2 id="bareme">Barème des allocations familiales au 1er avril 2026</h2>
'''+table(['Situation','Revenus ≤ plafond 1','Entre les plafonds','Au-delà du plafond 2'],bar)+'''
<h3>Plafonds de revenus 2026 (revenus 2024)</h3>
'''+table(['Enfants à charge','Plafond 1','Plafond 2'],pl)+'''
<h2 id="exemples">Exemples de montants</h2>
<div id="examples">'''+table(['Enfants','Revenus 2024','Majorations','Taux','Par mois','Par an'],ex)+'''</div>
<ul><li><b>2 enfants, 60 000 €</b> : sous le premier plafond, donc 152,25 € par mois, 1 827 € par an.</li>
<li><b>2 enfants, 90 000 €</b> : entre les deux plafonds, le montant est divisé par 2 : 76,13 €.</li>
<li><b>4 enfants, 95 000 €</b> : juste au-dessus du premier plafond pour 4 enfants (93 308 €). Le montant est divisé par 2 : 271,19 € + 2 majorations de 38,06 € = 347,31 €. Un complément dégressif peut s’ajouter.</li></ul>

<h2 id="comment">Comment ça marche, simplement</h2>
<p>Les allocations familiales sont versées par la CAF dès le <b>2e enfant</b> à charge. Le montant dépend de trois choses :</p>
<ul><li><b>Le nombre d’enfants</b> : plus il y en a, plus le montant est élevé.</li>
<li><b>Les revenus du foyer</b> de l’avant-dernière année. Deux plafonds découpent les familles en trois groupes : taux plein, montant ÷ 2, montant ÷ 4.</li>
<li><b>L’âge des enfants</b> : la majoration pour âge ajoute 76,13 € par enfant concerné (taux plein).</li></ul>
<p><b>Complément dégressif</b> : si vos revenus dépassent de peu un plafond, la CAF ajoute un petit complément pour éviter une baisse brutale. Ce simulateur ne le compte pas.</p>

<h2 id="conseils">Conseils et erreurs fréquentes</h2>
<ul><li><b>Le bon revenu</b> : pas votre salaire actuel, mais le revenu 2024 du foyer.</li>
<li><b>Majoration pour âge</b> : la nouvelle règle (18 ans) ne touche que les enfants nés depuis le 1er mars 2012. Les plus âgés gardent la règle des 14 ans.</li>
<li><b>Enfant qui travaille</b> : au-delà de 1 144,21 € net par mois, il ne compte plus.</li>
<li><b>Un seul enfant</b> : pas d’allocations familiales, elles commencent au 2e enfant.</li></ul>
<h2 id="faq" style="margin-top:22px">Questions fréquentes sur les allocations familiales</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (vérifiées le 30 novembre 2026) : <a href="https://www.caf.fr/professionnels/offres-et-services/accompagnement-des-allocataires/bareme-allocations-familiales" rel="nofollow">CAF – barème des allocations familiales</a> ; <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F13213" rel="nofollow">Service-public.fr – allocations familiales</a> ; <a href="https://www.service-public.gouv.fr/particuliers/actualites/A18828" rel="nofollow">Service-public.fr – majoration pour âge à 18 ans</a> ; <a href="https://www.service-public.gouv.fr/particuliers/actualites/A16506" rel="nofollow">Service-public.fr – revalorisation au 1er avril 2026</a> ; <a href="https://www.caf.fr/allocataires/actualites/actualites-nationales/calendrier-des-versements-de-vos-aides-en-2026" rel="nofollow">CAF – calendrier des versements 2026</a> ; <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F16947" rel="nofollow">Service-public.fr – enfant à charge</a>. Exemples calculés avec la formule de ce simulateur.</p>'''

out=build(P,'Allocations familiales 2026 : montant selon revenus et enfants (152,25 €)',
 'Allocations familiales au 1er avril 2026 : 152,25 € pour 2 enfants, 347,32 € pour 3, plafonds 79 980 € / 106 604 €, majoration pour âge à 14 ou 18 ans.',art,FAQ,form=form,calc=calc)
add_top(out,[('Par','Hong Life Calculators'),('Vérifié le','30 novembre 2026'),('Sources','CAF, Service-public.fr')],
 [('form','Simulateur'),('bareme','Barème 2026'),('exemples','Exemples'),('comment','Comment ça marche'),('conseils','Conseils'),('faq','Questions fréquentes')],'Sur cette page',('#examples','fr'))
print(out)
