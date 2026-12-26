"""France – congés payés (calcul des jours et de l'indemnité), enrichi le 10/12/2026.
Exemples calculés avec la formule du calculateur ci-dessous (réimplémentée en Python : conges()).
Calculateur corrigé : division par zéro si 0 mois (Infinity/NaN) ; ajout des mois d'arrêt maladie non professionnelle
(2 j ouvrables/mois, 24 j max), de la rémunération reconstituée à 80 % pour ces mois dans le 1/10e, du choix
jours ouvrables / jours ouvrés (30 / 25 par an) et du nombre de jours du mois pour le maintien (défaut 26 ou 21,67).
Sources officielles vérifiées le 10 décembre 2026 :
- economie.gouv.fr/entreprises/conges-payes (rédigé le 15/10/2026) : 2,5 j ouvrables/mois de travail effectif, 30 j (5 sem.) ;
  arrondi à l'entier supérieur (5 mois : 12,5 -> 13) ; ouvrables = lundi-samedi hors repos et fériés chômés ; ouvrés = 25 j/an ;
  période de référence 1er juin-31 mai (caisses de congés BTP/spectacle : 1er avril-31 mars) ; +2 j par enfant à charge
  (moins de 15 ans au 30 avril), plafond 30 j pour les 21 ans et plus ; maladie non pro : 2 j/mois, 24 j max par période
  (3 mois = 6 j) ; AT/MP : 2,5 j/mois sans limite ; période de prise inclut 1er mai-31 octobre, info 2 mois avant, ordre des
  départs 1 mois avant, pas de modification moins d'un mois avant ; congé principal 24 j max d'affilée, au moins 12 j continus
  entre 1er mai et 31 octobre ; fractionnement 3-5 j hors période = +1 j, 6 j ou plus = +2 j ; report non automatique hors
  accord ; maladie : report 15 mois, info du salarié dans le mois suivant la reprise (exemple : info 13 mai 2026 -> 13 août 2027) ;
  arrêt d'au moins 1 an : délai court dès la fin de la période ; indemnité = plus favorable entre maintien et 1/10e ;
  maladie non pro prise en compte à 80 % dans le 1/10e ; exemple 24 000 € / 2 000 € / 10 j ouvrés / 21 j -> 952,38 € vs 960 € ;
  indemnité compensatrice due à toute rupture (démission, licenciement y compris faute lourde, rupture conventionnelle, retraite),
  mentionnée sur le solde de tout compte ; caisses de congés BTP/transport/spectacle.
- code.travail.gouv.fr fiche F33359 « Comment est calculée l'indemnité de congés payés » (maj 06/02/2026) : éléments inclus/exclus
  (heures sup, primes d'ancienneté/assiduité, commissions, avantages en nature, indemnité de CP de l'an passé, prime de précarité
  inclus ; intéressement, participation, prime de bilan, prime de fin d'année, frais professionnels exclus) ; décompte :
  horaire réel, nombre moyen ou réel de jours ouvrables/ouvrés ; exemple 960 €.
- Légifrance L3141-24 (version du 24/04/2024, loi 2024-364) : dixième de la rémunération brute totale ; périodes du 7° de
  L3141-5 prises en compte à 80 % ; maintien = rémunération qu'il aurait perçue.
- code.travail.gouv.fr L3141-5-1 : 2 j ouvrables par mois, limite de 24 j ouvrables par période de référence (7° de L3141-5),
  rétroactif au 1er décembre 2009, délai de 2 ans pour agir.
- code.travail.gouv.fr L3141-28 : indemnité compensatrice due que la rupture vienne du salarié ou de l'employeur ; décès -> ayants droit.
- code.travail.gouv.fr contribution fractionnement (maj 06/11/2026) : 12 j consécutifs entre 1er mai et 31 oct + au moins 3 j
  entre 1er nov et 30 avril ; 6 j+ = 2 j, 3-5 j = 1 j ; 5e semaine exclue ; renonciation expresse possible ; accord d'entreprise
  ou de branche peut prévoir autre chose.
- entreprendre.service-public.gouv.fr A17308 (loi du 22 avril 2024, en vigueur le 24/04/2024) : exemple 2 mois d'arrêt -> 29 j ;
  maladie professionnelle 2,5 j/mois ; info du salarié par LRAR, lettre remise en main propre, courrier ou bulletin de paie.
Non repris (non vérifié aujourd'hui) : chiffres des fiches service-public F2258/F33789 (site indisponible le 10/12/2026),
nombre moyen « officiel » de jours ouvrables par mois (26 et 21,67 sont présentés comme 6 x 52 / 12 et 5 x 52 / 12).
"""
import sys, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/fr/conges-payes.html'
CHK = '10 décembre 2026'


def conges(m, b, s, d, ms=0, ouvres=False, nj=0):
    m = max(0, min(12, m)); ms = max(0, min(12 - m, ms))
    raw = 2.5 * m + min(24, 2 * ms)
    j = min(25, math.ceil(raw * 5 / 6 - 1e-9)) if ouvres else min(30, math.ceil(raw - 1e-9))
    rec = 0.8 * s * ms; base = b + rec
    nj = nj if nj > 0 else (65 / 3 if ouvres else 26)
    if not j: return dict(j=0, dix=0, mt=0, best=0)
    dix = base / 10 * d / j; mt = s / nj * d
    return dict(j=j, dix=dix, mt=mt, best=max(dix, mt), base=base, rec=rec)


def e(x, d=2):
    return f"{x:,.{d}f}".replace(',', ' ').replace('.', ',') + ' €'


def jr(x):
    return f"{x:g}".replace('.', ',')

# ---------- exemples ----------
E1 = conges(12, 36000, 3000, 12)
E2 = conges(12, 24000, 2000, 10, ouvres=True, nj=21)
E3 = conges(12, 33000, 2500, 24)
E4 = conges(12, 30000, 2800, 12)
E5 = conges(9, 22500, 2500, 12, ms=3)
E6 = conges(0, 0, 2200, 24, ms=12)
E7 = conges(12, 30000, 2500, 18)  # départ avec 18 j non pris
assert abs(E2['mt'] - 952.38) < 0.01 and abs(E2['dix'] - 960) < 1e-6

acq = []
for mm in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]:
    raw = 2.5 * mm
    acq.append([f'{mm} mois', jr(raw), str(math.ceil(raw - 1e-9)), str(min(25, math.ceil(raw * 5 / 6 - 1e-9)))])

sick = []
for w, ms in [(12, 0), (11, 1), (10, 2), (9, 3), (6, 6), (0, 12)]:
    raw = 2.5 * w + min(24, 2 * ms)
    sick.append([f'{w} mois', f'{ms} mois', jr(2.5 * w), jr(2 * ms), f'<b>{math.ceil(raw - 1e-9)} jours</b>' if ms else f'{math.ceil(raw)} jours'])

ex_rows = []
for lab, r, sal, note in [
    ('Année complète, salaire stable', E1, '3 000 € / mois, 36 000 € sur la période, 12 j ouvrables', ''),
    ('Exemple officiel (jours ouvrés)', E2, '2 000 € / mois, 24 000 €, 10 j ouvrés, mois de 21 j', ''),
    ('Heures sup et commissions', E3, '2 500 € / mois, 33 000 € avec variables, 24 j ouvrables', ''),
    ('Augmentation récente', E4, '2 800 € / mois aujourd’hui, 30 000 € sur la période, 12 j', ''),
    ('9 mois travaillés + 3 mois de maladie', E5, '2 500 € / mois, 22 500 € perçus, 12 j', ''),
]:
    ex_rows.append([lab, sal, f"{r['j']} j", e(r['dix']), e(r['mt']), '<b>' + e(r['best']) + '</b>'])

form = '''<form class="card" id="form" onsubmit="return false"><h2>Vos données</h2><label class="f"><span>Mois de travail effectif sur la période (1er juin – 31 mai)</span><input id="m" inputmode="decimal" value="12"><small>Comptez aussi les congés payés, le congé maternité ou paternité, l’accident du travail et la maladie professionnelle.</small></label><label class="f"><span>Mois d’arrêt maladie non professionnelle</span><input id="ms" inputmode="decimal" value="0"><small>2 jours de congé par mois d’arrêt, 24 jours au maximum par période.</small></label><label class="f"><span>Décompte utilisé dans l’entreprise</span><select id="u"><option value="a" selected>Jours ouvrables (30 par an)</option><option value="o">Jours ouvrés (25 par an)</option></select></label><label class="f"><span>Rémunération brute perçue sur la période (€)</span><input id="b" inputmode="decimal" value="36000"><small>Salaire, heures sup, commissions, primes liées au travail. Pas l’intéressement ni la participation.</small></label><label class="f"><span>Salaire mensuel brut actuel (€)</span><input id="s" inputmode="decimal" value="3000"></label><label class="f"><span>Jours de congé pris (dans le décompte choisi)</span><input id="d" inputmode="decimal" value="12"></label><label class="f"><span>Jours ouvrables (ou ouvrés) du mois des congés</span><input id="nj" inputmode="decimal" value="" placeholder="moyenne : 26 (ouvrables) ou 21,67 (ouvrés)"><small>Laissez vide pour la moyenne. Votre service paie peut utiliser le nombre réel du mois.</small></label></form>'''

calc = '''function calc(){const ou=$('u')&&$('u').value==='o',m=Math.max(0,Math.min(12,num('m'))),ms=Math.max(0,Math.min(12-m,num('ms'))),raw=2.5*m+Math.min(24,2*ms),
 j=ou?Math.min(25,Math.ceil(raw*5/6-1e-9)):Math.min(30,Math.ceil(raw-1e-9)),s=num('s'),rec=.8*s*ms,base=num('b')+rec,d=Math.max(0,num('d')),nj=num('nj')>0?num('nj'):(ou?65/3:26),un=ou?'jours ouvrés':'jours ouvrables';
 if(!j)return big('Indemnité de congés payés',eur2(0),'Aucun jour acquis : indiquez au moins un mois de travail ou d’arrêt');
 const dix=base/10*d/j,mt=s/nj*d,rows=[['Jours acquis sur la période',j+' '+un],['Dont jours liés à l’arrêt maladie',ms?(Math.min(24,2*ms)).toLocaleString('fr-FR')+' jours ouvrables':'aucun'],['Base du 1/10e',eur2(base)+(rec?' (dont '+eur2(rec)+' de salaire reconstitué à 80 %)':'')],['Règle du dixième',eur2(dix)],['Maintien de salaire ('+nj.toLocaleString('fr-FR',{maximumFractionDigits:2})+' j dans le mois)',eur2(mt)],['Méthode la plus favorable',dix>mt?'dixième':(dix<mt?'maintien de salaire':'égalité'),'t']];
 return big('Indemnité de congés payés',eur2(Math.max(dix,mt)),d.toLocaleString('fr-FR')+' '+un+' pris')+kv(rows)+(d>j?'<p class="note">Vous indiquez plus de jours pris que de jours acquis : les jours en trop ne sont pas des congés payés de cette période.</p>':'')}'''

FAQ = [
    ("Combien de jours de congés payés pour un an de travail ?",
     "<b>30 jours ouvrables</b>, soit 5 semaines, pour une période de référence complète (1er juin – 31 mai). C’est 2,5 jours par mois. Si votre entreprise compte en jours ouvrés (du lundi au vendredi), cela fait 25 jours ouvrés : la durée réelle de vos vacances est la même."),
    ("Combien de jours de congés pour 6 mois de travail ?",
     "6 × 2,5 = <b>15 jours ouvrables</b>. Pour 5 mois, on trouve 12,5 jours, arrondis à 13 : la loi arrondit toujours à l’entier supérieur, jamais en dessous."),
    ("Est-ce qu’on acquiert des congés pendant un arrêt maladie ?",
     "Oui, depuis la loi du 22 avril 2024. Un arrêt pour maladie ou accident non professionnel donne <b>2 jours ouvrables par mois</b>, dans la limite de 24 jours par période de référence. Un accident du travail ou une maladie professionnelle donne 2,5 jours par mois, comme si vous aviez travaillé, sans limite de durée."),
    ("Combien de congés si j’ai été malade toute l’année ?",
     "24 jours ouvrables, soit 4 semaines. C’est le plafond prévu pour la maladie non professionnelle. Vous aurez donc une semaine de moins qu’un collègue qui a travaillé toute l’année."),
    ("Comment est calculée l’indemnité de congés payés ?",
     f"L’employeur fait deux calculs : le dixième (10 % du brut gagné sur la période, au prorata des jours pris) et le maintien de salaire (ce que vous auriez touché en travaillant). Il vous verse <b>le plus élevé</b>. Avec 36 000 € bruts sur l’année et 12 jours ouvrables pris, le dixième donne {e(E1['dix'])} et le maintien {e(E1['mt'])} : vous touchez {e(E1['best'])}."),
    ("Quand la règle du dixième est-elle plus avantageuse ?",
     "Surtout quand vous avez eu beaucoup d’heures supplémentaires, de commissions ou de primes liées au travail pendant la période. Le maintien de salaire, lui, gagne souvent après une augmentation récente, car il se base sur votre salaire actuel."),
    ("Quelle différence entre jours ouvrables et jours ouvrés ?",
     "Les jours ouvrables vont du lundi au samedi, sauf jours fériés chômés : 6 par semaine. Les jours ouvrés sont les jours réellement travaillés dans l’entreprise, en général du lundi au vendredi : 5 par semaine. Une semaine de vacances coûte donc 6 jours ouvrables ou 5 jours ouvrés."),
    ("Quelle est la période de référence des congés payés ?",
     "Par défaut, du <b>1er juin au 31 mai</b>. La période en cours va du 1er juin 2026 au 31 mai 2027. Dans le BTP et le spectacle, où une caisse de congés paie les vacances, elle va du 1er avril au 31 mars. Un accord collectif peut fixer d’autres dates."),
    ("Ai-je droit à des jours de fractionnement ?",
     "Si vous prenez une partie de vos 4 premières semaines entre le 1er novembre et le 30 avril : 1 jour en plus pour 3 à 5 jours pris à cette période, 2 jours pour 6 jours ou plus. Il faut aussi avoir pris au moins 12 jours d’affilée entre le 1er mai et le 31 octobre. La 5e semaine ne compte pas, et un accord collectif peut supprimer ces jours."),
    ("Que deviennent mes congés non pris si je démissionne ?",
     "Ils vous sont payés sous forme d’indemnité compensatrice de congés payés, calculée de la même façon (dixième ou maintien). Elle est due quelle que soit la rupture : démission, licenciement, même pour faute lourde, rupture conventionnelle ou départ en retraite. Elle figure sur le reçu pour solde de tout compte."),
    ("Combien de temps pour poser des congés acquis pendant un arrêt maladie ?",
     "15 mois. Le délai démarre quand l’employeur vous informe, après votre reprise, du nombre de jours qu’il vous reste et de la date limite. Il doit le faire dans le mois qui suit votre retour, par exemple sur le bulletin de paie. Un accord collectif peut prévoir un délai plus long."),
]

art = f'''
<h2 id="regles">Les chiffres à connaître en 2026-2027</h2>
<p>En France, chaque mois de travail vous fait gagner <b>2,5 jours ouvrables</b> de congés payés. Sur une année complète, cela donne 30 jours, soit 5 semaines. La période qui compte pour gagner ces jours s’appelle la <i>période de référence</i> : elle va du 1er juin au 31 mai. Les jours gagnés entre le 1er juin 2026 et le 31 mai 2027 se prendront donc, en principe, à partir de mai 2027.</p>
{table(['Règle', 'Valeur', 'Ce que ça veut dire'], [
    ['Acquisition', '2,5 jours ouvrables par mois', '30 jours (5 semaines) pour une période complète'],
    ['En jours ouvrés', '25 jours par an', 'Même durée de vacances, compté du lundi au vendredi'],
    ['Arrondi', 'À l’entier supérieur', '5 mois = 12,5 jours, donc 13 jours'],
    ['Période de référence', '1er juin – 31 mai', 'BTP et spectacle (caisse de congés) : 1er avril – 31 mars'],
    ['Arrêt maladie non professionnelle', '2 jours ouvrables par mois', '24 jours au maximum par période'],
    ['Accident du travail, maladie professionnelle', '2,5 jours par mois', 'Compte comme du travail, sans limite'],
    ['Congé principal', '24 jours ouvrables au plus d’affilée', 'Au moins 12 jours continus entre le 1er mai et le 31 octobre'],
    ['Fractionnement', '+1 ou +2 jours', '3 à 5 jours, ou 6 jours et plus, pris du 1er novembre au 30 avril'],
    ['Indemnité', 'Le plus favorable', 'Entre 1/10e de la rémunération brute et maintien du salaire'],
    ['Report après maladie', '15 mois', 'À partir de l’information donnée par l’employeur'],
])}
<p>Ces règles viennent du Code du travail. Votre convention collective ou un accord d’entreprise peut être plus généreux : jours d’ancienneté, période de référence différente, autre règle pour le fractionnement. Si votre bulletin de paie affiche plus de jours que ce calculateur, ce n’est donc pas forcément une erreur.</p>

<h2 id="jours">Combien de jours selon le nombre de mois travaillés</h2>
<p>Le calcul est le même pour tout le monde : temps plein, temps partiel, CDD ou CDI. Une personne à mi-temps gagne autant de jours qu’une personne à 35 heures. Ce qui change, c’est le montant payé pendant ces jours, pas leur nombre.</p>
{table(['Mois travaillés', 'Calcul exact', 'Jours ouvrables acquis', 'Équivalent en jours ouvrés'], acq)}
<p class="note">La colonne « jours ouvrés » applique le rapport 25/30 et arrondit au-dessus. Les entreprises qui comptent en jours ouvrés doivent garantir au moins autant de vacances qu’en jours ouvrables : vérifiez le compteur de votre bulletin.</p>
<p>Un « mois » ici ne veut pas dire un mois civil. La loi prévoit aussi des équivalences : 4 semaines ou 24 jours de travail valent un mois. C’est utile pour un CDD qui commence le 15 du mois, ou pour un emploi saisonnier.</p>

<h2 id="ouvrables">Jours ouvrables ou jours ouvrés : la même semaine, deux façons de compter</h2>
<p>C’est la source de confusion la plus fréquente sur les fiches de paie. Un jour <i>ouvrable</i>, c’est tout jour de la semaine sauf le dimanche (ou le jour de repos hebdomadaire) et les jours fériés chômés. Il y en a 6 par semaine. Un jour <i>ouvré</i>, c’est un jour où l’entreprise travaille vraiment, souvent du lundi au vendredi. Il y en a 5.</p>
<p>Prenons une semaine de vacances du lundi au dimanche. En jours ouvrables, on vous décompte 6 jours, samedi compris, même si vous ne travaillez jamais le samedi. En jours ouvrés, on vous décompte 5 jours. Sur l’année, 30 jours ouvrables et 25 jours ouvrés donnent exactement 5 semaines. Si un jour férié chômé tombe dans votre semaine de congé, on vous décompte un jour de moins.</p>
<p>Le décompte commence le premier jour où vous auriez dû travailler et s’arrête la veille de votre retour. Partir un vendredi soir et revenir le lundi suivant 8 jours plus tard, c’est une semaine : 6 jours ouvrables.</p>

<h2 id="indemnite">Combien vous touchez : le dixième contre le maintien de salaire</h2>
<p>Pendant vos vacances, vous ne recevez pas de salaire au sens strict, mais une <i>indemnité de congés payés</i>. Votre employeur doit la calculer de deux façons et garder la plus haute.</p>
<p>Voici le cas le plus simple. Vous gagnez 3 000 € bruts par mois depuis un an, soit 36 000 € sur la période, et vous posez 12 jours ouvrables (deux semaines). Avec le dixième : 36 000 € ÷ 10 = 3 600 € pour 30 jours, donc 3 600 × 12 ÷ 30 = <b>{e(E1['dix'])}</b>. Avec le maintien : 3 000 € ÷ 26 jours × 12 = {e(E1['mt'])}. Le dixième gagne de {e(E1['dix'] - E1['mt'])}.</p>
<p><b>La règle du dixième.</b> On additionne tout le brut gagné pendant la période de référence, on prend 10 %, puis on répartit cette somme sur les jours acquis. Entrent dans le calcul : le salaire de base, les heures supplémentaires, le travail de nuit, les commissions, la prime d’ancienneté ou d’assiduité versée chaque mois, les avantages en nature, l’indemnité de congés de l’année d’avant et la prime de précarité d’un CDD. N’entrent pas : l’intéressement, la participation, la prime de bilan, la prime de fin d’année et les remboursements de frais.</p>
<p><b>Le maintien de salaire.</b> On regarde ce que vous auriez gagné si vous aviez travaillé ces jours-là. Le service paie peut se baser sur l’horaire réel du mois (la méthode jugée la plus juste), sur un nombre moyen de jours ou sur le nombre réel de jours du mois. Ce calculateur prend par défaut une moyenne : 6 × 52 ÷ 12 = 26 jours ouvrables, ou 5 × 52 ÷ 12 = 21,67 jours ouvrés. Vous pouvez saisir le nombre exact de votre mois.</p>

<h2 id="exemples">Exemples chiffrés</h2>
<p>Tous les montants ci-dessous sont bruts et sortent de la formule du calculateur. Le deuxième reprend l’exemple publié par l’administration (mois de 21 jours ouvrés, 10 jours posés).</p>
<div id="ex-table">{table(['Situation', 'Données', 'Jours acquis', 'Dixième', 'Maintien', 'Vous touchez'], ex_rows)}</div>
<p>Dans le troisième cas, les 33 000 € incluent des heures supplémentaires et des commissions : le salaire de base seul ferait 30 000 €. Ces variables gonflent le dixième ({e(E3['dix'])} pour 4 semaines) alors que le maintien reste calé sur 2 500 € ({e(E3['mt'])}). L’écart dépasse {e(math.floor(E3['dix'] - E3['mt']), 0)}.</p>
<p>Le quatrième cas montre l’inverse. Vous avez été augmenté à 2 800 € il y a quelques mois, mais votre brut de la période n’est que de 30 000 €. Le dixième donne {e(E4['dix'])}, le maintien {e(E4['mt'])} : c’est le maintien qui l’emporte.</p>
<p>Le cinquième cas mélange travail et maladie. Neuf mois travaillés donnent 22,5 jours, trois mois d’arrêt en donnent 6 : 28,5 jours, arrondis à <b>{E5['j']} jours</b>. Pour le dixième, les mois d’arrêt comptent pour 80 % du salaire que vous auriez touché : 0,8 × 2 500 × 3 = {e(E5['rec'], 0)}, ajoutés aux 22 500 € perçus. Pour 12 jours posés, le dixième donne {e(E5['dix'])} contre {e(E5['mt'])} en maintien.</p>

<h2 id="maladie">Arrêt maladie : ce qui a changé avec la loi du 22 avril 2024</h2>
<p>Pendant longtemps, un salarié en arrêt maladie ordinaire ne gagnait aucun jour de congé. Or le droit de l’Union européenne garantit au moins 4 semaines de congés payés par an, malade ou non. La loi du 22 avril 2024, en vigueur depuis le 24 avril 2024, a donc changé le Code du travail.</p>
{table(['Mois travaillés', 'Mois d’arrêt maladie', 'Jours « travail »', 'Jours « maladie »', 'Total acquis'], sick)}
<p>Le plafond de 24 jours ne vise que les jours gagnés pendant la maladie. Il correspond aux 4 semaines minimum garanties par le droit européen. Avec deux mois d’arrêt en août et septembre, l’administration arrive à 29 jours sur la période : 5 jours en juin-juillet, 4 jours pour l’arrêt, 20 jours d’octobre à mai.</p>
<p>Pour un accident du travail ou une maladie professionnelle, c’est plus favorable : l’arrêt compte comme du travail effectif, donc 2,5 jours par mois, et la durée n’est plus limitée.</p>
<h3>Le report de 15 mois</h3>
<p>Si la maladie vous a empêché de poser vos congés, vous ne les perdez pas tout de suite. Au retour, votre employeur a <b>un mois</b> pour vous dire combien de jours il vous reste et jusqu’à quand les prendre. Il peut le faire par lettre recommandée, lettre remise en main propre ou simplement sur le bulletin de paie. À partir de cette information, vous avez 15 mois. L’exemple de l’administration : information le 13 mai 2026, congés à prendre au plus tard le 13 août 2027.</p>
<p>Cas particulier : un arrêt d’au moins un an. Le délai de 15 mois démarre alors à la fin de la période de référence. Si vous ne reprenez pas avant la fin de ces 15 mois, les jours sont perdus. Si vous reprenez avant, le délai s’arrête jusqu’à l’information de l’employeur, puis repart pour le temps qui restait.</p>
<p>La loi est rétroactive jusqu’au 1er décembre 2009, avec un délai de deux ans pour réclamer après son entrée en vigueur quand on est toujours salarié. Ce délai est passé depuis avril 2026. Un ancien salarié dispose, lui, d’un délai de trois ans pour réclamer.</p>

<h2 id="fractionnement">Fractionnement : gagner 1 ou 2 jours en partant l’hiver</h2>
<p>Vos 4 premières semaines forment le <i>congé principal</i>. On ne peut pas en prendre plus de 24 jours ouvrables d’affilée, sauf exceptions (contraintes géographiques particulières, personne handicapée ou âgée en perte d’autonomie au foyer). Au moins 12 jours doivent être pris en continu entre le 1er mai et le 31 octobre.</p>
<p>Si une partie du congé principal est prise entre le 1er novembre et le 30 avril, la loi vous donne des jours en plus. Quelques cas concrets, sans accord collectif contraire :</p>
<ul>
<li>18 jours en juillet, 6 jours à Noël : 2 jours de fractionnement.</li>
<li>20 jours en août, 4 jours en février : 1 jour.</li>
<li>24 jours en été, puis la 5e semaine en décembre : 0 jour, car la 5e semaine n’entre pas dans le calcul.</li>
</ul>
<p>Attention, beaucoup d’entreprises font signer une renonciation à ces jours quand le salarié demande lui-même à fractionner. C’est permis si la renonciation est claire. Un accord d’entreprise ou de branche peut aussi les supprimer. Regardez votre convention avant de compter dessus.</p>

<h2 id="depart">Quand le contrat s’arrête : l’indemnité compensatrice</h2>
<p>Les jours acquis et pas encore pris ne disparaissent pas avec le contrat. Ils sont payés dans le solde de tout compte, sous le nom d’<i>indemnité compensatrice de congés payés</i>. Démission, licenciement, faute lourde, rupture conventionnelle, fin de CDD, départ en retraite : elle est due dans tous les cas. Si le salarié décède, elle revient à ses ayants droit.</p>
<p>Le calcul est le même que pour des vacances. Exemple : vous partez avec 18 jours ouvrables non pris, 30 000 € bruts sur la période et un salaire actuel de 2 500 €. Dixième : 3 000 × 18 ÷ 30 = {e(E7['dix'])}. Maintien : 2 500 ÷ 26 × 18 = {e(E7['mt'])}. On vous doit <b>{e(E7['best'])}</b> bruts. N’oubliez pas les jours de la période en cours : depuis le 1er juin, vous en gagnez aussi, et ils s’ajoutent au compteur.</p>
<p>Dans le BTP, le transport et le spectacle, c’est une caisse de congés payés qui verse l’indemnité, pas l’employeur. Celui-ci vous remet un certificat à présenter à la caisse.</p>

<h2 id="pratique">Conseils pour vérifier votre bulletin de paie</h2>
<p>Votre bulletin doit indiquer les dates de vos congés et le montant de l’indemnité. Il affiche souvent deux compteurs : « N-1 » (les jours de la période close au 31 mai, à prendre maintenant) et « N » (ceux que vous êtes en train d’acquérir). Si le chiffre vous paraît faux, comparez-le au tableau des mois ci-dessus.</p>
<p>Le dixième est souvent recalculé une fois par an, au 31 mai, et la différence versée en régularisation sur la paie de juin. Si vous avez fait beaucoup d’heures supplémentaires, surveillez cette ligne.</p>
<p>Un parent a droit à 2 jours de plus par enfant à charge de moins de 15 ans au 30 avril (ou handicapé, sans limite d’âge). À partir de 21 ans, ces jours ne s’ajoutent que jusqu’à 30 jours au total : ils servent donc surtout à ceux qui n’ont pas une année complète.</p>
<p>Enfin, l’employeur fixe l’ordre des départs. Il doit annoncer la période de congés au moins deux mois avant son ouverture, vos dates au moins un mois avant le départ, et ne peut pas les changer à moins d’un mois, sauf circonstances exceptionnelles. Notre conseil : demandez vos dates d’été par écrit dès le printemps.</p>

<h2 id="faq" style="margin-top:22px">Questions fréquentes</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (vérifiées le {CHK}) : <a href="https://www.economie.gouv.fr/entreprises/conges-payes" rel="nofollow">economie.gouv.fr – Congés payés</a> ; <a href="https://code.travail.gouv.fr/fiche-service-public/comment-est-calculee-lindemnite-de-conges-payes-du-salarie" rel="nofollow">Code du travail numérique – calcul de l’indemnité</a> ; <a href="https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000049461568/" rel="nofollow">Légifrance – art. L3141-24</a> ; <a href="https://code.travail.gouv.fr/code-du-travail/l3141-5-1" rel="nofollow">art. L3141-5-1</a> ; <a href="https://code.travail.gouv.fr/code-du-travail/l3141-28" rel="nofollow">art. L3141-28</a> ; <a href="https://code.travail.gouv.fr/contribution/conges-payes-les-jours-supplementaires-pour-fractionnement" rel="nofollow">Code du travail numérique – fractionnement</a> ; <a href="https://entreprendre.service-public.gouv.fr/actualites/A17308" rel="nofollow">Service-public.fr – congés et maladie (loi du 22 avril 2024)</a>. Exemples calculés avec la formule de ce calculateur. Simulation indicative : votre convention collective peut prévoir mieux.</p>'''

out = build(P, 'Congés payés 2026 : calcul des jours et de l’indemnité (1/10e ou maintien)',
            'Calculez vos congés payés : 2,5 jours par mois, 30 jours par an, 2 jours par mois en arrêt maladie, et l’indemnité la plus favorable entre 1/10e et maintien.',
            art, FAQ, form=form, calc=calc)
add_top(out, [('Par', 'Calculatrices Hong Life'), ('Vérifié le', CHK), ('Sources', 'Code du travail, economie.gouv.fr, Service-public.fr')],
        [('form', 'Calculateur'), ('regles', 'Les chiffres 2026-2027'), ('jours', 'Jours selon les mois'), ('ouvrables', 'Ouvrables ou ouvrés'),
         ('indemnite', 'Dixième ou maintien'), ('exemples', 'Exemples chiffrés'), ('maladie', 'Arrêt maladie'), ('fractionnement', 'Fractionnement'),
         ('depart', 'Fin de contrat'), ('pratique', 'Vérifier son bulletin'), ('faq', 'Questions fréquentes')], 'Sur cette page',
        views=('#ex-table', 'fr'))
print(out)
for k, v in [('E1', E1), ('E2', E2), ('E3', E3), ('E4', E4), ('E5', E5), ('E6', E6), ('E7', E7)]: print(k, v)
