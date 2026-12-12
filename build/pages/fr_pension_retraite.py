"""France – Estimation de la retraite de base (régime général), enrichi le 12/12/2026.
Exemples calculés avec la formule de ce simulateur (refaite en Python : pension()).

Simulateur corrigé (ids sam, t, rq, ag conservés) :
- Décote : l'ancienne version ne retenait que les trimestres manquants par rapport à la durée exigée, sauf à 67 ans pile.
  Service-public F19666 : on retient le PLUS PETIT des deux nombres (trimestres manquants pour la durée, ou trimestres
  entre l'âge de départ et 67 ans, arrondi au supérieur), plafonné à 20. Ex. 30 000 €, 150/172 trimestres à 66 ans :
  avant 37,5 % (818 €/mois), maintenant 47,5 % (1 036 €/mois).
- Ajout de la surcote (#sc, 1,25 % par trimestre au-delà du taux plein après l'âge légal, F19643).
- Ajout facultatif des points Agirc-Arrco (#pts) × valeur de service 1,4386 € (circulaire Agirc-Arrco 2025-16-SG-DRJ).
- Mention du minimum contributif quand la pension à taux plein est sous 903,93 €.
- Garde-fou rq = 0.

Sources officielles vérifiées le 12/12/2026 :
- circulaire Cnav 2026-01 du 05/01/2026 : PASS 2026 48 060 € (4 005 €/mois), pension maximale 24 030 €/an (2 002,50 €/mois).
- circulaire Cnav 2025-29 : revalorisation des pensions de base 0,9 % au 01/01/2026 (coefficient 1,009).
- circulaire Cnav 2025-33 + service-public A15703 (12/02/2026) : minimum contributif 9 075,50 €/an (756,29 €/mois),
  majoré 10 847,22 €/an (903,93 €/mois), plafond retraites personnelles 1 410,89 €/mois.
- lassuranceretraite.fr « âge de départ » : âges légaux et trimestres par génération, avant/après le 1er septembre 2026; 67 ans.
- service-public A18997 (15–17/07/2026) : suspension de la réforme 2023 jusqu'en 2028 (LFSS 2026, loi 2025-1403 du 30/12/2025),
  pour les retraites prenant effet à partir du 1er septembre 2026.
- service-public F21552 (vérifié 01/09/2026) : formule, 25 meilleures années (24/23 avec enfants), revenus plafonnés au PASS.
- service-public F19666 / F19643 (vérifiés 01/01/2026) : décote 0,625 point par trimestre, max 20, plus petit des deux nombres;
  surcote 1,25 % par trimestre; exemple né 1/07/1964, 63 ans, 159/170 -> 43,125 %.
- Agirc-Arrco circulaire 2025-16-SG-DRJ (paramètres 2026) : valeur d'achat 20,1877 €, valeur de service 1,4386 € (depuis 1/11/2025),
  taux de calcul des points 6,20 % (T1) / 17 % (T2), cotisations 7,87 % / 21,59 % (127 %).
Laissé de côté (non vérifié sur une source officielle aujourd'hui) : nouvelle valeur du point Agirc-Arrco au 1/11/2026
(+1,4 % annoncé par la presse, page officielle introuvable), coefficient de solidarité Agirc-Arrco, montants ASPA 2026,
règles détaillées carrière longue au-delà du tableau, majoration de 10 % pour 3 enfants (non revérifiée).
"""
import sys, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/fr/pension-retraite.html'
CHK = '12 décembre 2026'
PASS = 48060
PT = 1.4386


def pension(sam, t, rq, ag, sc=0, pts=0):
    s = min(sam, PASS)
    ma = max(0, rq - t); mb = max(0, math.ceil((67 - ag) * 4 - 1e-9)); miss = min(20, ma, mb)
    taux = .5 - miss * .00625; pro = min(1, t / rq) if rq > 0 else 0
    sur = 0 if miss > 0 else max(0, sc) * .0125
    p = s * taux * pro * (1 + sur)
    return dict(p=p, m=p / 12, taux=taux, miss=miss, pro=pro, sur=sur, comp=pts * PT)


def old(sam, t, rq, ag):
    s = min(sam, PASS); miss = min(20, max(0, rq - t)); full = ag >= 67
    taux = .5 if full else .5 - miss * .00625
    return s * taux * min(1, t / rq)


def e(x, d=0):
    return f"{x:,.{d}f}".replace(',', ' ').replace('.', ',') + ' €'


def pc(x):
    s = f"{x*100:.3f}".rstrip('0').rstrip('.')
    return s.replace('.', ',') + ' %'


EX = [
    ('Petite carrière complète', 20000, 172, 172, 64, 0),
    ('Salaire moyen, 4 trimestres manquants', 35000, 168, 172, 64, 0),
    ('Salaire au plafond, carrière complète', 48060, 172, 172, 64, 0),
    ('Carrière hachée, départ à 66 ans', 30000, 150, 172, 66, 0),
    ('Même carrière, départ à 67 ans', 30000, 150, 172, 67, 0),
    ('Un an de plus après le taux plein', 40000, 176, 172, 65, 4),
    ('Né en juillet 1964, départ à 63 ans', 30000, 159, 170, 63, 0),
]
R = [pension(*x[1:]) for x in EX]
rows = []
for x, r in zip(EX, R):
    rows.append([x[0], e(x[1]), f"{x[2]} / {x[3]}", f"{x[4]} ans", pc(r['taux']) + (f" + surcote {pc(r['sur'])}" if r['sur'] else ''), e(r['m']), e(r['p'])])
EXT = table(['Situation', 'Salaire annuel moyen', 'Trimestres', 'Départ', 'Taux', 'Par mois (brut)', 'Par an (brut)'], rows).replace('<table class="tbl">', '<table class="tbl" id="ex-table">', 1)

# tableau des montants pour 172/172 à taux plein
AMT = [15000, 20000, 25000, 30000, 35000, 40000, 45000, 48060]
amt_rows = [[e(a), e(pension(a, 172, 172, 64)['m']), e(pension(a, 168, 172, 64)['m']), e(pension(a, 164, 172, 64)['m'])] for a in AMT]
AMTT = table(['Salaire annuel moyen', 'Taux plein (172/172)', '4 trimestres manquants', '8 trimestres manquants'], amt_rows)

GEN = table(['Année de naissance', 'Âge légal', 'Trimestres pour le taux plein'], [
    ['1963', '62 ans et 9 mois', '170'],
    ['1964', '62 ans et 9 mois (au lieu de 63 ans)', '170 (au lieu de 171)'],
    ['1er janvier – 31 mars 1965', '62 ans et 9 mois', '170'],
    ['1er avril – 31 décembre 1965', '63 ans', '171'],
    ['1966', '63 ans et 3 mois', '172'],
    ['1967', '63 ans et 6 mois', '172'],
    ['1968', '63 ans et 9 mois', '172'],
    ['1969 et après', '64 ans', '172'],
])

DEC = table(['Trimestres manquants retenus', 'Taux de la pension', 'Perte par rapport au taux plein'],
            [[str(n), pc(.5 - n * .00625), pc(n * .00625 / .5)] for n in (0, 1, 2, 4, 8, 12, 16, 20)])

FIG = table(['Paramètre', 'Valeur 2026', 'Ce que ça veut dire'], [
    ['Plafond annuel de la Sécurité sociale (PASS)', '48 060 € (4 005 € par mois)', 'au-delà, le salaire ne compte pas pour la retraite de base'],
    ['Retraite de base maximale', '24 030 € par an (2 002,50 € par mois)', '50 % du PASS, hors surcote et majorations'],
    ['Taux plein', '50 %', 'avec tous vos trimestres, ou à 67 ans'],
    ['Décote', '−0,625 point par trimestre manquant, 20 au plus', 'taux le plus bas : 37,5 %'],
    ['Surcote', '+1,25 % par trimestre en plus', 'trimestres cotisés après l’âge légal et au-delà du taux plein'],
    ['Âge du taux plein automatique', '67 ans', 'pour les personnes nées à partir de 1955'],
    ['Minimum contributif', '756,29 € par mois (903,93 € majoré)', 'pour une carrière complète, au prorata sinon'],
    ['Plafond pour toucher le minimum', '1 410,89 € par mois', 'total de vos retraites personnelles, base + complémentaire'],
    ['Revalorisation au 1er janvier 2026', '+0,9 %', 'pensions de base déjà versées'],
    ['Point Agirc-Arrco', 'achat 20,1877 € · valeur 1,4386 €', 'valeur de service fixée au 1er novembre 2025'],
])

# Agirc-Arrco : points pour un an
def pts_year(sal):
    t1 = min(sal, PASS); t2 = max(0, min(sal, 8 * PASS) - PASS)
    return (t1 * .062 + t2 * .17) / 20.1877
PY35 = pts_year(35000); PY60 = pts_year(60000)

form = '''<form class="card" id="form" onsubmit="return false"><h2>Vos données</h2><label class="f"><span>Salaire annuel moyen des 25 meilleures années (€, plafonné au PASS)</span><input id="sam" inputmode="decimal" value="35000"><small>Plafond 2026 : 48 060 €. Montant brut, déjà revalorisé.</small></label><label class="f"><span>Trimestres validés au départ</span><input id="t" inputmode="decimal" value="168"></label><label class="f"><span>Trimestres requis pour votre génération</span><input id="rq" inputmode="decimal" value="172"><small>170 à 172 selon l’année de naissance (tableau plus bas). Votre relevé : info-retraite.fr.</small></label><label class="f"><span>Âge de départ</span><input id="ag" inputmode="decimal" value="64"><small>En années, par ex. 62,75 pour 62 ans et 9 mois.</small></label><label class="f"><span>Trimestres de surcote (facultatif)</span><input id="sc" inputmode="decimal" value="0"><small>Trimestres cotisés après l’âge légal, au-delà du nombre requis.</small></label><label class="f"><span>Points Agirc-Arrco (facultatif)</span><input id="pts" inputmode="decimal" value="0"><small>Total indiqué sur votre relevé de points.</small></label></form>'''

calc = '''function calc(){const sam=Math.min(num('sam'),48060),t=num('t'),rq=num('rq'),ag=num('ag'),sc=Math.max(0,num('sc')),pts=Math.max(0,num('pts'));
 if(rq<=0)return big('Pension de base brute','—','Indiquez le nombre de trimestres requis');
 const ma=Math.max(0,rq-t),mb=Math.max(0,Math.ceil((67-ag)*4-1e-9)),miss=Math.min(20,ma,mb),taux=.5-miss*.00625,pro=Math.min(1,t/rq),sur=miss>0?0:sc*.0125,p=sam*taux*pro*(1+sur),comp=pts*1.4386;
 const rows=[['Taux appliqué',pc(taux,3)+(sur?' + surcote '+pc(sur,2):'')],['Décote',miss?miss+' trimestre'+(miss>1?'s':'')+' (le plus petit de '+ma+' manquants et '+mb+' avant 67 ans)':'aucune'],['Proratisation',t+' / '+rq]];
 if(pts>0)rows.push(['Agirc-Arrco ('+pts.toLocaleString('fr-FR')+' points × 1,4386 €)',eur(comp/12,0)+' / mois'],['Total base + complémentaire',eur((p+comp)/12,0)+' / mois brut','t']);
 else rows.push(['À ajouter','retraite complémentaire Agirc-Arrco (points × 1,4386 €)','t']);
 const note=(!miss&&p/12<903.93)?'<p class="note">À taux plein, une petite pension peut être portée au minimum contributif : jusqu’à 903,93 € brut par mois en 2026 (756,29 € pour la part non majorée), au prorata de la carrière, si vos retraites personnelles ne dépassent pas 1 410,89 € par mois.</p>':'';
 return big('Pension de base brute',eur(p/12,0)+' / mois',eur(p,0)+' par an')+kv(rows)+note}'''

B, M, C, D, E67, S, G = R
OD = old(30000, 150, 172, 66)

FAQ = [
    ('Combien touche-t-on de retraite avec 2 000 € brut par mois ?',
     f'Avec un salaire annuel moyen de 24 000 € et une carrière complète, la retraite de base est de {e(pension(24000,172,172,64)["m"])} brut par mois. Il faut y ajouter la complémentaire Agirc-Arrco, qui dépend de vos points. Les salaires des 25 meilleures années sont revalorisés avant le calcul : votre moyenne peut donc être un peu différente de votre salaire actuel.'),
    ('Quel est le montant maximum de la retraite de base en 2026 ?',
     '24 030 € par an, soit 2 002,50 € brut par mois : la moitié du plafond de la Sécurité sociale (48 060 €). On ne peut le dépasser qu’avec une surcote ou une majoration, par exemple pour enfants.'),
    ('Combien de trimestres faut-il pour partir à taux plein ?',
     '170 trimestres pour les personnes nées en 1963, en 1964 et entre janvier et mars 1965 ; 171 pour celles nées d’avril à décembre 1965 ; 172 à partir de 1966. Ces chiffres valent pour les retraites qui commencent à partir du 1er septembre 2026. À 67 ans, le taux plein est acquis quel que soit le nombre de trimestres.'),
    ('La réforme des retraites est-elle suspendue ?',
     'Oui, jusqu’en 2028. La loi de financement de la Sécurité sociale pour 2026 a gelé le recul de l’âge prévu par la réforme de 2023. Pour une retraite qui prend effet à partir du 1er septembre 2026, une personne née en 1964 peut partir à 62 ans et 9 mois avec 170 trimestres, au lieu de 63 ans et 171 trimestres.'),
    ('Combien perd-on par trimestre manquant ?',
     f'Le taux baisse de 0,625 point par trimestre, soit 1,25 % de la pension en moins. Avec 35 000 € de salaire moyen et 4 trimestres manquants, la pension passe d’environ {e(pension(35000,172,172,64)["m"])} à {e(M["m"])} par mois : la décote et la proratisation jouent toutes les deux. Cette baisse est définitive.'),
    ('Faut-il attendre 67 ans pour éviter la décote ?',
     f'Pas forcément. La caisse retient le plus petit nombre entre les trimestres qui manquent et les trimestres qui vous séparent de 67 ans. À 66 ans, il ne peut donc pas y avoir plus de 4 trimestres de décote, même s’il vous manque 22 trimestres.'),
    ('Que rapporte une année de travail en plus après le taux plein ?',
     f'Quatre trimestres de surcote, soit +5 % sur la pension de base. Pour 40 000 € de salaire moyen, cela fait {e(S["m"])} au lieu de {e(pension(40000,176,172,65)["m"])} par mois. La surcote n’est pas limitée par le maximum de 2 002,50 €.'),
    ('Qu’est-ce que le minimum contributif en 2026 ?',
     'C’est un plancher pour ceux qui partent à taux plein avec de petits salaires : 756,29 € brut par mois, ou 903,93 € si vous avez au moins 120 trimestres cotisés. Il est réduit si la carrière est incomplète et n’est versé que si l’ensemble de vos retraites personnelles ne dépasse pas 1 410,89 € par mois.'),
    ('Comment calculer sa retraite complémentaire Agirc-Arrco ?',
     f'On multiplie le nombre de points par la valeur du point, 1,4386 € (valeur fixée au 1er novembre 2025). Avec 3 000 points, cela fait {e(3000*PT)} brut par an, soit {e(3000*PT/12)} par mois. Le nombre de points figure sur votre relevé.'),
    ('Le montant affiché est-il brut ou net ?',
     'Brut. Sur la retraite de base, des prélèvements sociaux (CSG, CRDS, Casa) peuvent s’appliquer selon votre revenu fiscal ; leur taux exact dépend de votre situation, nous ne l’intégrons pas ici. Votre caisse vous indique le net sur la notification de pension.'),
]

art = f'''
<p>En 2026, la retraite de base d’un salarié du privé vaut au plus <b>50 %</b> de son salaire annuel moyen, plafonné à 48 060 € : soit 2 002,50 € brut par mois au maximum. Il faut 170 à 172 trimestres selon l’année de naissance pour l’avoir à taux plein, ou attendre 67 ans. Avec 35 000 € de salaire moyen et une carrière complète, on obtient {e(pension(35000,172,172,64)["m"])} brut par mois, avant la complémentaire Agirc-Arrco.</p>

<h2 id="exemples">Sept situations calculées</h2>
<p>Les montants ci-dessous sortent du simulateur de cette page. Ce sont des retraites de base brutes, sans la complémentaire.</p>
{EXT}
<p>Regardez les deux lignes à 30 000 € avec 150 trimestres. À 66 ans, la décote n’est que de 4 trimestres, parce qu’il ne reste que 4 trimestres avant 67 ans. Partir un an plus tard ne rapporte alors que {e(E67["m"] - D["m"])} par mois. La proratisation (150 sur 172) reste la même dans les deux cas : elle ne disparaît jamais, même à 67 ans.</p>
<p>La dernière ligne reprend l’exemple de Service-Public : une personne née le 1er juillet 1964 qui part à 63 ans avec 159 trimestres sur 170. Il lui en manque 11 pour la durée et 16 avant ses 67 ans. On garde 11, le taux tombe à 43,125 %.</p>

<h2 id="formule">Comment la caisse fait le calcul</h2>
<p>La formule tient en une ligne : salaire annuel moyen × taux × trimestres validés ÷ trimestres requis. Chaque morceau a ses règles.</p>
<h3>Le salaire annuel moyen</h3>
<p>C’est la moyenne de vos 25 meilleures années de salaire brut. On prend 24 années si vous avez une majoration pour un enfant, 23 à partir de deux. Chaque salaire annuel est d’abord limité au plafond de la Sécurité sociale de l’année concernée, puis revalorisé avec les coefficients en vigueur à votre départ. L’année du départ ne compte pas.</p>
<p>Concrètement, un cadre qui a gagné 70 000 € par an n’aura jamais plus que le plafond dans la moyenne. Les années à temps partiel, de chômage ou de congé parental tirent la moyenne vers le bas seulement si elles font partie des 25 meilleures, ce qui arrive surtout dans les carrières courtes.</p>
<h3>Le taux</h3>
<p>Le taux plein est de 50 %. S’il vous manque des trimestres et que vous partez avant 67 ans, on enlève 0,625 point par trimestre. La caisse compte de deux façons : les trimestres qui manquent par rapport à la durée exigée, et les trimestres entre votre âge de départ et 67 ans. Elle garde le plus petit nombre, arrondi au trimestre supérieur, et jamais plus de 20.</p>
{DEC}
<h3>La proratisation</h3>
<p>Si vous avez 150 trimestres sur 172, la pension est multipliée par 150/172, soit environ 87 %. Les trimestres en trop ne font pas monter ce rapport au-dessus de 1. Ils peuvent en revanche donner une surcote : +1,25 % par trimestre cotisé après l’âge légal, une fois le taux plein atteint.</p>

<h2 id="age">Âge de départ et trimestres selon l’année de naissance</h2>
<p>La réforme de 2023 devait repousser l’âge légal jusqu’à 64 ans. La loi de financement de la Sécurité sociale pour 2026 l’a suspendue jusqu’en 2028. Pour les retraites qui prennent effet à partir du 1er septembre 2026, l’Assurance retraite applique ce tableau :</p>
{GEN}
<p>Pour une retraite partie avant le 1er septembre 2026, ce sont les anciennes règles : par exemple 63 ans et 171 trimestres pour une personne née en 1964. Quelle que soit l’année, le taux plein est automatique à 67 ans pour les personnes nées à partir de 1955. Les carrières longues, les personnes handicapées ou en incapacité ont des âges de départ anticipé à part.</p>
<p>Un conseil simple : ne vous fiez pas à un tableau pour vos trimestres. Le relevé de carrière sur info-retraite.fr contient parfois des trous (stage, service militaire, emploi à l’étranger, petits boulots déclarés tard). Une correction faite à 55 ans prend quelques semaines ; à la veille du départ, elle peut retarder le premier versement.</p>

<h2 id="chiffres">Les chiffres officiels de 2026</h2>
{FIG}

<h2 id="montants">Retraite de base selon le salaire moyen</h2>
<p>Pour une personne née en 1969 ou après (172 trimestres requis) qui part à 64 ans. Les colonnes de droite montrent ce que coûtent quatre ou huit trimestres manquants : la décote et la proratisation s’ajoutent.</p>
{AMTT}
<p>Huit trimestres manquants, c’est deux ans. Sur un salaire moyen de 35 000 €, cela fait environ {e(pension(35000,172,172,64)["m"]-pension(35000,164,172,64)["m"])} de moins chaque mois, pendant toute la retraite. Racheter des trimestres ou travailler un peu plus longtemps peut valoir le coup ; faites le calcul avant de décider.</p>

<h2 id="complementaire">Et la complémentaire Agirc-Arrco ?</h2>
<p>Pour la plupart des salariés, la complémentaire représente une bonne part de la retraite totale. Elle fonctionne en points. Chaque année, vos cotisations achètent des points au prix de 20,1877 € en 2026. Sur la part du salaire sous le plafond, le taux qui sert à compter les points est de 6,20 % ; au-dessus, il est de 17 %. On paie en réalité 127 % de ce taux, mais le surplus ne donne pas de points.</p>
<p>Un salarié à 35 000 € brut par an gagne ainsi environ {PY35:.1f} points en 2026 ({e(35000*.062)} ÷ 20,1877 €). À 60 000 €, c’est environ {PY60:.1f} points, car la part au-dessus de 48 060 € compte davantage. À la retraite, chaque point vaut 1,4386 € par an (valeur fixée au 1er novembre 2025, revue chaque année en novembre). Un an à 35 000 € rapporte donc environ {e(PY35*PT)} de complémentaire par an.</p>
<p>Entrez votre total de points dans le simulateur : il ajoute la complémentaire et donne le total brut par mois.</p>

<h2 id="cas">Ce qui change le résultat</h2>
<h3>Vous avez eu des enfants</h3>
<p>Chaque enfant peut donner des trimestres en plus (maternité, éducation), et le salaire moyen se calcule alors sur 24 ou 23 années. Ces trimestres sont souvent ce qui permet d’atteindre le taux plein sans attendre.</p>
<h3>Vous avez un petit salaire</h3>
<p>Si vous partez à taux plein et que votre pension de base est faible, le minimum contributif peut la relever : 756,29 € brut par mois, ou 903,93 € avec au moins 120 trimestres cotisés. Il est proratisé si la carrière est incomplète, et réservé aux retraités dont l’ensemble des pensions personnelles ne dépasse pas 1 410,89 € par mois. Le simulateur affiche un rappel dans ce cas.</p>
<h3>Vous avez travaillé dans plusieurs régimes</h3>
<p>Fonctionnaire, indépendant, agricole : chaque régime calcule sa part. Les trimestres de tous les régimes de base comptent pour le taux, mais le salaire moyen du régime général ne reprend que les salaires du privé. Le simulateur ne donne que la part régime général.</p>
<h3>Vous continuez à travailler après le taux plein</h3>
<p>Chaque trimestre complet cotisé après l’âge légal, au-delà du nombre requis, ajoute 1,25 %. Indiquez-les dans le champ surcote. Une année entière, c’est +5 %, versés à vie.</p>

<h2 id="faq" style="margin-top:22px">Questions fréquentes</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (vérifiées le {CHK}) : <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F21552" rel="nofollow">Service-Public – Montant de la retraite du salarié du secteur privé</a> ; <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F19666" rel="nofollow">Service-Public – Décote</a> ; <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F19643" rel="nofollow">Service-Public – Surcote</a> ; <a href="https://www.service-public.gouv.fr/particuliers/actualites/A18997" rel="nofollow">Service-Public – Suspension de la réforme des retraites</a> ; <a href="https://www.service-public.gouv.fr/particuliers/actualites/A15703" rel="nofollow">Service-Public – Minimum contributif 2026</a> ; <a href="https://www.lassuranceretraite.fr/portail-info/sites/pub/home/actif/age-depart/age-depart-retraite.html" rel="nofollow">L’Assurance retraite – Âge de départ</a> ; <a href="https://legislation.lassuranceretraite.fr/Pdf/circulaire_cnav_2026_01_05012026.pdf" rel="nofollow">Circulaire Cnav 2026-01 (PASS, pension maximale)</a> ; <a href="https://legislation.lassuranceretraite.fr/Pdf/circulaire_cnav_2025_29_22122025.pdf" rel="nofollow">Circulaire Cnav 2025-29 (revalorisation 0,9 %)</a> ; <a href="https://legislation.lassuranceretraite.fr/Pdf/circulaire_cnav_2025_33_23122025.pdf" rel="nofollow">Circulaire Cnav 2025-33 (minimum contributif)</a> ; <a href="https://www.agirc-arrco.fr/storage/CirculaireAgircArrco2025-16sg-drj.pdf" rel="nofollow">Agirc-Arrco – Paramètres 2026</a>. Exemples calculés avec la formule de ce simulateur. Estimation indicative : seul votre relevé et votre caisse font foi.</p>'''

out = build(P, 'Calcul retraite de base 2026 : montant, décote, trimestres par génération',
            'Retraite de base 2026 : 50 % du salaire moyen plafonné à 48 060 €, max 2 002,50 €/mois, décote 0,625 point par trimestre, 170 à 172 trimestres. Exemples chiffrés.',
            art, FAQ, form=form, calc=calc)
add_top(out, [('Par', 'Hong Life Calculators'), ('Vérifié le', CHK), ('Sources', 'Service-Public, Assurance retraite, Agirc-Arrco')],
        [('form', 'Simulateur'), ('exemples', 'Sept situations calculées'), ('formule', 'Comment la caisse calcule'),
         ('age', 'Âge et trimestres par génération'), ('chiffres', 'Chiffres officiels 2026'), ('montants', 'Montant selon le salaire'),
         ('complementaire', 'Agirc-Arrco'), ('cas', 'Ce qui change le résultat'), ('faq', 'Questions fréquentes')],
        'Sur cette page', views=('#ex-table', 'fr'))
print(out)
for x, r in zip(EX, R): print(x[0], round(r['m'], 2), r['taux'], r['miss'])
print('old D', round(OD / 12, 2), 'PY', PY35, PY60)
