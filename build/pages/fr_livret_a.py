"""France – intérêts du Livret A, LDDS et LEP (règle des quinzaines), enrichi le 11/12/2026.
Exemples calculés avec la formule du calculateur ci-dessous (réimplémentée en Python : interets()).
Calculateur corrigé :
 - le taux de 1,7 % était appliqué à toute l'année 2026, alors que le Livret A / LDDS était à 1,7 % en janvier,
   1,5 % du 1er février au 31 juillet et 1,7 % depuis le 1er août 2026 (LEP : 2,7 % en janvier puis 2,5 %).
   Le calculateur applique désormais le taux de chaque quinzaine (mode « Année 2026 », par défaut) ou un taux
   constant au choix (mode « taux actuel sur 12 mois ») ;
 - le solde au 1er janvier était plafonné au plafond de versement : un livret qui dépasse le plafond grâce aux
   intérêts capitalisés continue pourtant de rapporter sur tout son solde. Seuls les versements sont bloqués ;
 - ajout d'un retrait (montant + quinzaine), avec la règle de date de valeur des retraits.
Sources officielles vérifiées le 11 décembre 2026 :
- service-public.gouv.fr F2365 (Livret A, vérifié le 01/08/2026) : toute personne physique, sans condition d'âge, de nationalité
  ni de résidence fiscale ; un seul Livret A par personne (amende 2 % de l'encours du 2e livret, non réclamée sous 50 €) ;
  plafond 22 950 € (personnes physiques), 76 500 € associations / syndicats de copropriété (100 000 € au-delà de 100 lots),
  pas de plafond pour les organismes HLM ; dépôt et retrait minimum 10 € (1,50 € à La Banque Postale) ; opérations gratuites ;
  taux 1,7 % (arrêté du 28 juillet 2026, du 1er août 2026 au 31 janvier 2027) ; intérêts calculés par quinzaines (1er et 16) ;
  versement jusqu'au 15 -> valeur 16 ; versement à partir du 16 -> valeur 1er du mois suivant ; retrait jusqu'au 15 -> valeur
  dernier jour du mois précédent ; retrait à partir du 16 -> valeur 15 ; intérêts ajoutés au capital le 31 décembre,
  ils peuvent dépasser le plafond et rapportent l'année suivante ; clôture en cours d'année : intérêts jusqu'à la clôture ;
  exonération d'impôt sur le revenu et de prélèvements sociaux ; mineur : pas de retrait avant 16 ans.
- service-public.gouv.fr F2368 (LDDS, vérifié le 01/08/2026) : plafond 12 000 € ; taux 1,7 % (1er août 2026 – 31 janvier 2027) ;
  domicile fiscal en France, pas de LDDS pour une personne rattachée au foyer de ses parents ; un par contribuable, deux par foyer
  (couple marié ou pacsé) ; 10 € minimum en pratique ; quinzaines ; intérêts au 31 décembre ; exonération.
- service-public.gouv.fr F2367 (LEP, vérifié le 01/08/2026) : taux 2,50 % ; plafond 10 000 € (exemple 9 850 + 180 = 10 030 €) ;
  30 € à l'ouverture, 10 € par versement ; RFR 2026 métropole 23 028 € (1 part), 29 177 € (1,5), 35 326 € (2), +6 149 € par
  demi-part ; avis N-1 ou N-2 ; un par personne, deux par foyer ; exonération ; quinzaines.
- service-public.gouv.fr A15818 (15/07/2026, maj 31/07/2026) : Livret A 1,5 % du 1er février au 31 juillet 2026, 1,7 % au 1er août
  2026 ; LEP maintenu à 2,5 % (la formule donnait 2,2 %) ; LDDS 1,7 % du 1er août 2026 au 31 janvier 2027.
- info.gouv.fr « Le taux du livret A augmente à compter du 1er août 2026 » (31/07/2026) : Livret A et LDDS 1,5 % -> 1,7 %, LEP 2,5 %.
- banque-france.fr communiqué du 15/01/2026 : Livret A 1,7 % -> 1,5 %, LEP 2,7 % -> 2,5 % ; actualité du 30/01/2026 : au
  1er février 2026, LDDS = taux du Livret A.
- banque-france.fr communiqué du 15/07/2026 (CP-Livret-A-LEP-Juillet-2026.pdf) : proposition 1,7 % / LEP 2,5 % ; révision semestrielle.
- economie.gouv.fr « baisse des taux ... au 1er août 2025 » : Livret A 2,4 % -> 1,7 %, LEP 3,5 % -> 2,7 % au 1er août 2025.
- info.gouv.fr communiqué Matignon du 3/11/2026 « Relèvement du plafond du Livret A » : plafond de 22 950 € (inchangé depuis 2013)
  porté entre 25 000 et 30 000 € en février 2027 ; montant exact non fixé.
Non repris (non vérifié ou pas encore publié au 11/12/2026) : taux au 1er février 2027 (la proposition de la Banque de France
est attendue mi-janvier ; seules des estimations privées circulent) ; montant exact du futur plafond ; date d'entrée en vigueur
des taux de février 2025 ; plafonds LEP outre-mer détaillés (seulement cités en note).
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/fr/livret-a-interets.html'
CHK = '11 décembre 2026'

# Taux 2026 par quinzaine (1 = 1er-15 janvier ... 24 = 16-31 décembre)
SCHED = {
    'A': [1.7] * 2 + [1.5] * 12 + [1.7] * 10,
    'D': [1.7] * 2 + [1.5] * 12 + [1.7] * 10,
    'L': [2.7] * 2 + [2.5] * 22,
}
NOW = {'A': 1.7, 'D': 1.7, 'L': 2.5}
PLAF = {'A': 22950, 'D': 12000, 'L': 10000}


def interets(k='A', s=10000, v=0, q=13, r=0, w=24, mode='2026'):
    """s = solde au 1er janvier ; v = versement fait pendant la quinzaine q (rapporte à partir de q+1) ;
    r = retrait fait pendant la quinzaine w (cesse de rapporter dès la quinzaine w)."""
    pl = PLAF[k]
    q = min(24, max(1, round(q))); w = min(24, max(1, round(w)))
    r = min(max(0, r), s + (v if q < w else 0))
    room = pl - s + (r if w <= q else 0)
    v = min(max(0, v), max(0, room))
    rates = SCHED[k] if mode == '2026' else [NOW[k]] * 24
    tot = 0; part_s = part_v = part_r = 0
    for i in range(1, 25):
        t = rates[i - 1] / 100 / 24
        part_s += s * t
        if i > q: part_v += v * t
        if i >= w: part_r -= r * t
    tot = part_s + part_v + part_r
    return dict(i=tot, s=part_s, v=part_v, r=part_r, vv=v, rr=r, fin=s + v - r + tot, avg=sum(rates) / 24)


def e(x, d=2):
    return f"{x:,.{d}f}".replace(',', ' ').replace('.', ',') + ' €'


def pc(x):
    return f"{x:.4g}".replace('.', ',') + ' %'


E1 = interets('A', 10000, 2000, 13)           # valeurs par défaut du calculateur
E2 = interets('A', 10000)
E2c = interets('A', 10000, mode='now')
E3 = interets('A', 22950)
E4 = interets('L', 10000)
E5 = interets('D', 12000, r=3000, w=5)        # retrait le 10 mars
E6a = interets('A', 0, 3000, 19)              # versement le 15 octobre (quinzaine 19)
E6b = interets('A', 0, 3000, 20)              # versement le 16 octobre (quinzaine 20)
E7 = interets('A', 23500)                     # solde au-dessus du plafond grâce aux intérêts
assert abs(E2['i'] - 160) < 1e-9 and abs(E2c['i'] - 170) < 1e-9 and abs(E4['i'] - 251.6666) < 0.01

amounts = []
for a in [1000, 3000, 5000, 10000, 15000, 22950]:
    x = interets('A', a); y = interets('A', a, mode='now')
    amounts.append([e(a, 0), e(x['i']), e(y['i']), e(y['i'] / 12)])

ex_rows = [
    ['Livret A, 10 000 € toute l’année', 'Aucun mouvement', e(E2['i']), e(E2['fin'])],
    ['Livret A, 10 000 € + 2 000 € versés le 10 juillet', 'Versement en quinzaine 13, rapporte dès le 16 juillet', e(E1['i']), e(E1['fin'])],
    ['Livret A plein, 22 950 €', 'Aucun mouvement', e(E3['i']), e(E3['fin'])],
    ['LEP plein, 10 000 €', 'Aucun mouvement', e(E4['i']), e(E4['fin'])],
    ['LDDS, 12 000 €, retrait de 3 000 € le 10 mars', 'Le retrait cesse de rapporter dès le 1er mars', e(E5['i']), e(E5['fin'])],
    ['Livret A à 23 500 € (intérêts capitalisés)', 'Au-dessus du plafond, tout le solde rapporte', e(E7['i']), e(E7['fin'])],
]

hist = [
    ['Jusqu’au 31 juillet 2025', '2,4 %', '2,4 %', '3,5 %'],
    ['1er août 2025 – 31 janvier 2026', '1,7 %', '1,7 %', '2,7 %'],
    ['1er février 2026 – 31 juillet 2026', '1,5 %', '1,5 %', '2,5 %'],
    ['Depuis le 1er août 2026 (jusqu’au 31 janvier 2027)', '<b>1,7 %</b>', '<b>1,7 %</b>', '<b>2,5 %</b>'],
]

quinz = []
for d, val_v, val_r in [('3 du mois', '16 du mois', 'dernier jour du mois précédent'),
                        ('15 du mois', '16 du mois', 'dernier jour du mois précédent'),
                        ('16 du mois', '1er du mois suivant', '15 du mois'),
                        ('28 du mois', '1er du mois suivant', '15 du mois')]:
    quinz.append([d, val_v, val_r])

form = '''<form class="card" id="form" onsubmit="return false"><h2>Vos données</h2><label class="f"><span>Livret</span><select id="l"><option value="1.7|22950" selected>Livret A – 1,7 % (plafond 22 950 €)</option><option value="1.7|12000">LDDS – 1,7 % (plafond 12 000 €)</option><option value="2.5|10000">LEP – 2,5 % (plafond 10 000 €)</option></select></label><label class="f"><span>Taux appliqués</span><select id="p"><option value="2026" selected>Année 2026 : taux réels de chaque quinzaine</option><option value="now">Taux actuel sur 12 mois (simulation)</option></select><small>2026 : Livret A et LDDS à 1,7 % en janvier, 1,5 % de février à juillet, 1,7 % depuis août. LEP : 2,7 % puis 2,5 %.</small></label><label class="f"><span>Solde au 1er janvier (€)</span><input id="s" inputmode="decimal" value="10000"><small>Intérêts de l’année précédente compris. Le solde peut dépasser le plafond.</small></label><label class="f"><span>Versement en cours d’année (€)</span><input id="v" inputmode="decimal" value="2000"></label><label class="f"><span>Quinzaine du versement (1 à 24)</span><input id="q" inputmode="decimal" value="13"><small>1 = 1er–15 janvier, 2 = 16–31 janvier, 13 = 1er–15 juillet, 24 = 16–31 décembre. Le versement rapporte à partir de la quinzaine suivante.</small></label><label class="f"><span>Retrait en cours d’année (€)</span><input id="r" inputmode="decimal" value="0"></label><label class="f"><span>Quinzaine du retrait (1 à 24)</span><input id="rq" inputmode="decimal" value="24"><small>La somme retirée ne rapporte plus rien dès le début de cette quinzaine.</small></label></form>'''

calc = '''function calc(){const k=$('l').selectedIndex,pl=[22950,12000,10000][k]||22950,now=[1.7,1.7,2.5][k]||1.7,md=$('p')?$('p').value:'2026',
 sc=k===2?[2.7,2.7].concat(Array(22).fill(2.5)):[1.7,1.7].concat(Array(12).fill(1.5),Array(10).fill(1.7)),rt=md==='now'?Array(24).fill(now):sc,
 s=Math.max(0,num('s')),q=Math.min(24,Math.max(1,Math.round(num('q')||1))),w=Math.min(24,Math.max(1,Math.round(num('rq')||24))),v0=Math.max(0,num('v')),
 r=Math.min(Math.max(0,num('r')),s+(q<w?v0:0)),room=pl-s+(w<=q?r:0),v=Math.min(v0,Math.max(0,room));
 let is=0,iv=0,ir=0;for(let i=1;i<=24;i++){const t=rt[i-1]/100/24;is+=s*t;if(i>q)iv+=v*t;if(i>=w)ir-=r*t}
 const tot=is+iv+ir,avg=rt.reduce((a,b)=>a+b,0)/24,rows=[['Taux '+(md==='now'?'appliqué':'moyen sur 2026'),avg.toLocaleString('fr-FR',{maximumFractionDigits:3})+' %'],['Intérêts sur le solde de départ',eur2(is)],['Intérêts sur le versement',eur2(iv)+(v<v0?' (versement limité à '+eur(v,0)+')':'')]];
 if(r>0)rows.push(['Intérêts perdus par le retrait',eur2(ir)]);rows.push(['Solde au 31 décembre, intérêts compris',eur2(s+v-r+tot),'t'],['Plafond de versement',eur(pl,0)]);
 return big('Intérêts sur l’année',eur2(tot),'crédités au 31 décembre, sans impôt ni prélèvements sociaux')+kv(rows)+(v<v0?'<p class="note">'+(v>0?'Le plafond bloque une partie du versement : seuls '+eur(v,0)+' peuvent être versés.':'Le solde atteint déjà le plafond : aucun versement n’est possible, mais tout le solde continue de rapporter.')+'</p>':'')}'''

FAQ = [
    ("Combien rapportent 10 000 € sur un Livret A en 2026 ?",
     f"<b>{e(E2['i'])}</b> pour l’année 2026, crédités le 31 décembre. Le taux n’a pas été de 1,7 % toute l’année : il est descendu à 1,5 % de février à juillet. Au taux actuel de 1,7 % sur douze mois pleins, 10 000 € rapporteraient {e(E2c['i'])}."),
    ("Quel est le taux du Livret A aujourd’hui ?",
     "<b>1,7 %</b> par an depuis le 1er août 2026, fixé par arrêté pour la période du 1er août 2026 au 31 janvier 2027. Le LDDS a le même taux. Le LEP est à 2,5 %."),
    ("Le taux du Livret A va-t-il changer le 1er février 2027 ?",
     "Les taux sont revus deux fois par an, au 1er février et au 1er août. La Banque de France propose un taux à la mi-janvier et le ministre de l’Économie décide. Au 11 décembre 2026, aucun taux officiel n’est publié pour février 2027 : les chiffres qui circulent sont des estimations."),
    ("Quel est le plafond du Livret A ?",
     "22 950 € de versements pour une personne. Le gouvernement a annoncé le 3 novembre 2026 un relèvement entre 25 000 et 30 000 € en février 2027, mais le montant exact n’est pas encore fixé. Le plafond du LDDS est de 12 000 €, celui du LEP de 10 000 €."),
    ("Qu’est-ce que la règle des quinzaines ?",
     "L’année est coupée en 24 quinzaines : du 1er au 15 et du 16 à la fin de chaque mois. Un euro ne rapporte que s’il reste sur le livret pendant une quinzaine entière. Un versement le 15 commence à rapporter le 16 ; un versement le 16 attend le 1er du mois suivant."),
    ("Quand les intérêts du Livret A sont-ils versés ?",
     "Une fois par an, le 31 décembre. Ils s’ajoutent au capital et rapportent à leur tour l’année suivante : c’est la capitalisation. Vous les voyez en général sur le relevé de début janvier. Si vous fermez le livret en cours d’année, la banque verse les intérêts acquis jusqu’à la clôture."),
    ("Faut-il déclarer les intérêts du Livret A aux impôts ?",
     "Non. Les intérêts du Livret A, du LDDS et du LEP sont exonérés d’impôt sur le revenu et de prélèvements sociaux. Le montant affiché par le calculateur est donc ce que vous touchez vraiment."),
    ("Peut-on avoir deux Livrets A ?",
     "Non, un seul par personne, toutes banques confondues. Un second livret doit être fermé, et l’administration peut appliquer une amende de 2 % de son solde (pas réclamée si elle fait moins de 50 €). En revanche, chaque membre de la famille, enfants compris, peut avoir le sien."),
    ("Mon Livret A dépasse 22 950 € : je perds des intérêts ?",
     f"Non. Le plafond limite les versements, pas le solde. Les intérêts capitalisés peuvent faire passer le livret au-dessus, et tout le solde continue de rapporter. Avec 23 500 € au 1er janvier 2026, vous touchez {e(E7['i'])}. Vous ne pouvez simplement plus rien verser tant que vous êtes au-dessus."),
    ("Quel est le versement minimum sur un Livret A ?",
     "10 € à l’ouverture et pour chaque versement ou retrait, dans la plupart des banques. À La Banque Postale, le minimum est de 1,50 €. Ouvrir, alimenter, retirer et fermer un Livret A est gratuit."),
    ("Qui a droit au LEP en 2026 ?",
     "Les personnes domiciliées fiscalement en France dont le revenu fiscal de référence ne dépasse pas 23 028 € pour une part (29 177 € pour 1,5 part, 35 326 € pour 2 parts, puis 6 149 € par demi-part en plus) en métropole. Si vous y avez droit, remplissez-le avant le Livret A : 2,5 % contre 1,7 %."),
]

art = f'''
<p><b>En décembre 2026, le Livret A et le LDDS rapportent 1,7 % par an et le LEP 2,5 %, sans impôt.</b> Sur l’année 2026, le taux du Livret A a bougé deux fois (1,5 % du 1er février au 31 juillet, puis 1,7 % depuis le 1er août) : 10 000 € laissés toute l’année rapportent donc <b>{e(E2['i'])}</b>, pas 170 €. Les intérêts sont calculés par quinzaines et crédités le 31 décembre.</p>

<h2 id="taux">Taux et plafonds en vigueur</h2>
<p>Les trois livrets ci-dessous sont des livrets d’<i>épargne réglementée</i> : c’est l’État, pas votre banque, qui fixe leur taux et leur plafond. Le taux est donc identique à la Caisse d’Épargne, à La Banque Postale ou dans une banque en ligne.</p>
{table(['Livret', 'Taux au 11/12/2026', 'Plafond des versements', 'Pour qui'], [
    ['Livret A', '<b>1,7 %</b>', '22 950 €', 'Toute personne, sans condition d’âge ni de revenu'],
    ['LDDS', '1,7 %', '12 000 €', 'Domicile fiscal en France, sans être rattaché au foyer de ses parents'],
    ['LEP', '<b>2,5 %</b>', '10 000 €', 'Revenus modestes (revenu fiscal de référence sous un plafond)'],
])}
<p>Les trois partagent les mêmes règles de base : intérêts calculés par quinzaines, crédités une fois par an le 31 décembre, ajoutés au capital, et exonérés d’impôt sur le revenu et de prélèvements sociaux. L’argent reste disponible à tout moment, sans frais.</p>
<h3>Comment le taux a changé depuis 2025</h3>
{table(['Période', 'Livret A', 'LDDS', 'LEP'], hist)}
<p>Les taux sont revus deux fois par an, au 1er février et au 1er août. Une formule tient compte de l’inflation et des taux à court terme. Mais le gouvernement peut s’en écarter : en août 2026, la formule donnait 2,2 % pour le LEP, et il a été maintenu à 2,5 %.</p>
<p>Pour février 2027, rien n’est encore officiel au 11 décembre 2026. La Banque de France fait sa proposition vers le 15 janvier. Le gouvernement a seulement annoncé, le 3 novembre 2026, que le plafond du Livret A passera de 22 950 € à un montant compris entre 25 000 et 30 000 € en février 2027. Ce calculateur sera mis à jour quand les chiffres seront publiés.</p>

<h2 id="combien">Combien rapporte votre livret en 2026</h2>
<p>Le tableau donne les intérêts d’un Livret A (ou d’un LDDS) sur lequel l’argent est resté du 1er janvier au 31 décembre 2026, sans mouvement. La deuxième colonne utilise les vrais taux de l’année. La troisième montre ce que donnerait le taux actuel sur douze mois, par exemple si le taux de 1,7 % restait en place en 2027.</p>
<div id="ex-amounts">{table(['Solde toute l’année', 'Intérêts 2026 (taux réels)', 'Au taux de 1,7 % sur 12 mois', 'Soit par mois'], amounts)}</div>
<p>En 2026, le taux moyen du Livret A est de 1,6 %. Le calcul est simple : 2 quinzaines à 1,7 % (janvier), 12 quinzaines à 1,5 % (février à juillet), 10 quinzaines à 1,7 % (août à décembre). Sur 10 000 €, cela fait 10 000 × (2 × 1,7 + 12 × 1,5 + 10 × 1,7) ÷ 24 ÷ 100 = 160 €.</p>

<h2 id="quinzaines">La règle des quinzaines, expliquée avec des dates</h2>
<p>Votre banque ne calcule pas les intérêts au jour près. Elle coupe chaque mois en deux : du 1er au 15, puis du 16 à la fin du mois. Cela fait 24 quinzaines par an. Pour chaque quinzaine, elle regarde la somme restée sur le livret <i>pendant toute la quinzaine</i>, et lui applique le taux annuel divisé par 24.</p>
<p>Ce qui compte, c’est la <i>date de valeur</i> : la date à partir de laquelle l’argent compte (ou cesse de compter) pour les intérêts. Elle n’est pas la même que la date où vous faites l’opération.</p>
{table(['Opération faite le…', 'Un versement rapporte à partir du…', 'Un retrait cesse de rapporter dès le…'], quinz)}
<p>Concrètement, un versement fait le 15 octobre rapporte dès le 16 octobre : 5 quinzaines jusqu’à la fin de l’année. Fait le 16 octobre, il attend le 1er novembre : 4 quinzaines. Sur 3 000 € à 1,7 %, la différence est de {e(E6a['i'] - E6b['i'])} ({e(E6a['i'])} contre {e(E6b['i'])}).</p>
<p>Pour les retraits, c’est l’inverse. Un retrait fait le 3 du mois perd les intérêts de toute la quinzaine en cours, et même un peu plus : la somme ne rapporte plus rien depuis la fin du mois précédent. Le bon réflexe est donc de <b>verser juste avant le 15 ou la fin du mois</b>, et de retirer juste après le 15 ou au tout début du mois… en gardant en tête que les montants en jeu sont faibles. Sur 1 000 €, une quinzaine à 1,7 % vaut environ 0,71 €.</p>

<h2 id="exemples">Exemples chiffrés</h2>
<p>Tous ces montants sortent de la formule du calculateur, avec les taux réels de 2026. Le deuxième exemple correspond aux valeurs déjà remplies dans le formulaire.</p>
<div id="ex-table">{table(['Situation', 'Détail', 'Intérêts 2026', 'Solde au 31/12'], ex_rows)}</div>
<p>Le versement de 2 000 € fait le 10 juillet tombe dans la quinzaine 13 (1er–15 juillet). Il compte à partir du 16 juillet : une quinzaine encore à 1,5 %, puis dix quinzaines à 1,7 %. Il rapporte {e(E1['v'])}, qui s’ajoutent aux 160 € du solde de départ.</p>
<p>Le LEP plein montre l’intérêt de ce livret : avec 10 000 €, il rapporte {e(E4['i'])} en 2026, contre 160 € sur un Livret A avec la même somme. Si vous remplissez les conditions de revenus, c’est le premier livret à remplir.</p>
<p>Pour le LDDS, le retrait de 3 000 € le 10 mars se fait dans la quinzaine 5. Ces 3 000 € ne rapportent plus rien depuis le 1er mars : ils ont rapporté seulement pour janvier et février. Le retrait coûte {e(-E5['r'])} d’intérêts sur l’année. Retiré le 16 mars, il aurait rapporté une quinzaine de plus.</p>

<h2 id="plafond">Le plafond : ce qu’il bloque, et ce qu’il ne bloque pas</h2>
<p>Le plafond de 22 950 € ne vise que vos versements. Une fois le livret à ce niveau, la banque refuse tout nouveau dépôt. Mais les intérêts, eux, s’ajoutent quand même le 31 décembre. Un Livret A rempli à 22 950 € début 2026 affiche {e(E3['fin'])} au 1er janvier 2027, et rapporte en 2027 sur tout ce montant.</p>
<p>Si vous retirez de l’argent d’un livret qui dépasse le plafond, vous ne pourrez reverser que jusqu’à 22 950 €. Exemple : livret à 23 400 €, retrait de 1 000 € (reste 22 400 €), vous pouvez reverser au plus 550 €. Les 450 € d’intérêts accumulés au-dessus du plafond ne se « rechargent » pas.</p>
<p>Le LEP suit la même logique, avec une nuance que l’administration illustre ainsi : 9 850 € versés plus 180 € d’intérêts donnent 10 030 €, et plus aucun versement n’est possible. Pour les associations et les syndicats de copropriété, le plafond du Livret A est de 76 500 € (100 000 € pour une copropriété de plus de 100 lots). Les organismes HLM n’ont pas de plafond.</p>

<h2 id="choisir">Livret A, LDDS ou LEP : lequel remplir en premier ?</h2>
<p>À taux égal, le Livret A et le LDDS se valent. Le seul choix qui change vraiment vos intérêts, c’est le LEP. Notre ordre conseillé :</p>
<ul>
<li><b>LEP</b> d’abord si vous y avez droit : 2,5 %, plafond 10 000 €.</li>
<li><b>Livret A</b> ensuite : 1,7 %, plafond 22 950 €, ouvert à tous, même aux enfants.</li>
<li><b>LDDS</b> pour les sommes au-delà : 1,7 %, plafond 12 000 €.</li>
</ul>
<p>Pour le LEP, la banque vérifie votre revenu fiscal de référence (RFR), le montant inscrit sur l’avis d’impôt. En 2026, en métropole, il ne doit pas dépasser 23 028 € pour une part, 29 177 € pour 1,5 part et 35 326 € pour 2 parts, plus 6 149 € par demi-part supplémentaire. Les plafonds sont plus élevés en Guadeloupe, Martinique, à La Réunion, en Guyane et à Mayotte. Le LEP se demande avec 30 € au minimum, puis 10 € par versement.</p>
<p>Un couple marié ou pacsé peut avoir deux LDDS et deux LEP, un par personne. Un enfant qui reste rattaché au foyer fiscal de ses parents ne peut pas avoir de LDDS, mais il peut avoir un Livret A.</p>

<h2 id="regles">Les règles à connaître</h2>
<p><b>Un seul Livret A par personne.</b> C’est vrai toutes banques confondues. La banque vous demande de déclarer sur l’honneur que vous n’en avez pas déjà un. En cas de doublon, l’administration fiscale peut réclamer une amende de 2 % du solde du second livret, sauf si elle est inférieure à 50 €.</p>
<p><b>Sans condition d’âge ni de nationalité.</b> N’importe quelle personne physique peut ouvrir un Livret A, même sans être résidente fiscale en France. Un mineur peut l’ouvrir seul, mais il ne peut pas retirer d’argent avant 16 ans. À partir de 16 ans, il peut retirer, sauf opposition de son représentant légal par lettre recommandée.</p>
<p><b>Les montants minimum.</b> 10 € par versement ou retrait dans la plupart des banques, 1,50 € à La Banque Postale. Toutes ces opérations sont gratuites, tout comme la clôture.</p>
<p><b>Pas d’impôt, pas de ligne sur la déclaration.</b> Les intérêts ne passent ni par l’impôt sur le revenu ni par les prélèvements sociaux. Un livret bancaire classique ou un compte à terme, lui, est imposé : pour le comparer au Livret A, regardez son taux après impôt, pas le taux affiché.</p>
<p><b>Fermeture en cours d’année.</b> La banque calcule et verse les intérêts acquis jusqu’à la date de clôture, en suivant la règle des quinzaines. Vous n’attendez pas le 31 décembre.</p>

<h2 id="faq" style="margin-top:22px">Questions fréquentes</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (vérifiées le {CHK}) : <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F2365" rel="nofollow">Service-public.fr – Livret A</a> ; <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F2368" rel="nofollow">Service-public.fr – LDDS</a> ; <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F2367" rel="nofollow">Service-public.fr – LEP</a> ; <a href="https://www.service-public.gouv.fr/particuliers/actualites/A15818" rel="nofollow">Service-public.fr – taux au 1er août 2026</a> ; <a href="https://www.info.gouv.fr/actualite/augmentation-du-taux-du-livret-a-a-compter-du-1er-aout-2026" rel="nofollow">info.gouv.fr – hausse au 1er août 2026</a> ; <a href="https://www.banque-france.fr/fr/actualites/livrets-depargne-reglementee-leur-remuneration-change-1" rel="nofollow">Banque de France – taux au 1er février 2026</a> ; <a href="https://www.economie.gouv.fr/actualites/epargne-reglementee-baisse-des-taux-du-livret-et-du-livret-depargne-populaire-au-1er" rel="nofollow">economie.gouv.fr – taux au 1er août 2025</a> ; <a href="https://www.info.gouv.fr/communique/relevement-du-plafond-du-livret-a" rel="nofollow">info.gouv.fr – relèvement du plafond (3 novembre 2026)</a>. Exemples calculés avec la formule de ce calculateur. Simulation indicative.</p>'''

out = build(P, 'Intérêts Livret A 2026 : calcul par quinzaines, taux 1,7 %, LDDS et LEP',
            'Calculez les intérêts 2026 de votre Livret A, LDDS (1,7 %) ou LEP (2,5 %) avec la règle des quinzaines : 10 000 € rapportent 160 € en 2026. Plafonds et règles.',
            art, FAQ, form=form, calc=calc)
add_top(out, [('Par', 'Calculatrices Hong Life'), ('Vérifié le', CHK), ('Sources', 'Service-public.fr, Banque de France, info.gouv.fr')],
        [('form', 'Calculateur'), ('taux', 'Taux et plafonds'), ('combien', 'Combien ça rapporte'), ('quinzaines', 'Règle des quinzaines'),
         ('exemples', 'Exemples chiffrés'), ('plafond', 'Le plafond'), ('choisir', 'Quel livret choisir'), ('regles', 'Règles à connaître'),
         ('faq', 'Questions fréquentes')], 'Sur cette page', views=('#ex-table', 'fr'))
print(out)
for k, v in [('E1', E1), ('E2', E2), ('E2c', E2c), ('E3', E3), ('E4', E4), ('E5', E5), ('E6a', E6a), ('E6b', E6b), ('E7', E7)]:
    print(k, {a: round(b, 4) for a, b in v.items()})
