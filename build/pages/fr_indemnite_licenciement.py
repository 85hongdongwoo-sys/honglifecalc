"""France – indemnité légale de licenciement (enriched 2026-12-10).

Page formula (unchanged in substance, made explicit):
  S = max(moyenne 12 derniers mois, moyenne 3 derniers mois)        (R1234-4)
  A = années + mois complets / 12                                   (R1234-1, months floored 0..11)
  A < 8 mois -> 0                                                   (L1234-9)
  I = S x (min(A,10)/4 + max(0,A-10)/3)                             (R1234-2)
  inaptitude d'origine professionnelle: 2 x I                       (L1226-14)
Calc changes: optional 3-month average input (s3), only whole months count, motive select
(licenciement / inaptitude pro x2 / faute grave ou lourde = 0), tax/social rows with the 2026 PASS.

Official sources checked 2026-12-10:
- code.travail.gouv.fr R1234-2: 1/4 de mois par année jusqu'à 10 ans, 1/3 à partir de 10 ans.
- code.travail.gouv.fr R1234-1: somme par année de service + mois au-delà des années pleines; année incomplète
  -> proportionnellement au nombre de mois complets.
- code.travail.gouv.fr L1234-9: CDI, 8 mois d'ancienneté ininterrompue, sauf faute grave; calcul fonction de la
  rémunération brute.
- code.travail.gouv.fr R1234-4: le plus favorable de la moyenne mensuelle des 12 derniers mois (ou de tous les mois
  si < 12) et du 1/3 des 3 derniers mois, primes annuelles/exceptionnelles au prorata.
- code.travail.gouv.fr fiche ministère « L'indemnité légale de licenciement » (2 July 2025): minimum; CDI; hors faute
  grave ou lourde; 8 mois à la date de notification; versée à la fin du préavis, exécuté ou non; ancienneté appréciée à
  la fin du préavis même dispensé; non cumulable avec l'indemnité conventionnelle; économique ou non, même calcul.
- code.travail.gouv.fr L1234-1: préavis 1 mois (6 mois à < 2 ans), 2 mois (2 ans et plus), hors faute grave.
- code.travail.gouv.fr L1234-5: indemnité compensatrice de préavis si non exécuté (sauf faute grave), cumulable avec
  l'indemnité de licenciement.
- code.travail.gouv.fr L1226-14: inaptitude (cas L1226-12 al. 2) -> indemnité spéciale = double de L1234-9, sauf
  convention plus favorable; pas due si refus abusif de reclassement.
- code.travail.gouv.fr L1235-3 (barème): 11+ salariés: 0 an max 1 mois; 1 an 1-2; 2 ans 3-3,5; 5 ans 3-6; 10 ans 3-10;
  20 ans 3-15,5; 29 ans et + 3-20 mois. Juge peut tenir compte des indemnités versées sauf l'indemnité de L1234-9.
- BOFiP BOI-RSA-CHAMP-20-40-10-30 (29/04/2025): hors PSE exonération IR à concurrence du montant légal ou
  conventionnel; au-delà, plus élevé de: montant légal/conv., 2 x rémunération brute annuelle de l'année civile
  précédente, 50 % de l'indemnité, ces deux derniers dans la limite de 6 PASS (en vigueur à la date du versement);
  faute grave/lourde: pas d'indemnité légale; rupture conventionnelle exonérée si pas de droit à pension de retraite.
- urssaf.fr « L'indemnité de licenciement pour motif personnel »: exonération de cotisations jusqu'au plus élevé de
  (légal/conv., 50 %, 2 x rémunération N-1) dans la limite de 2 PASS; > 10 PASS -> tout soumis; CSG-CRDS exonérée dans
  la limite du plus petit de (légal/conv., part exonérée de cotisations).
- urssaf.fr « Les indemnités de rupture conventionnelle »: indemnité au moins égale à l'indemnité légale de licenciement.
- CNAV circulaire 2026-01 (5 Jan 2026): PASS 2026 = 48 060 €/an, 4 005 €/mois (arrêté du 22 déc. 2025, JO 23 déc. 2025).
  -> 2 PASS = 96 120 €, 6 PASS = 288 360 €, 10 PASS = 480 600 €.
Left out (not verified today): CSG-CRDS rate, contribution patronale on rupture conventionnelle, SMIC amount,
treatment of sick-leave months in the reference salary, ancienneté rules for suspensions (maladie, congé parental),
PASS 2027 (not found published).
"""
import sys, math
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/fr/indemnite-licenciement.html'
CHK = '10 décembre 2026'
PASS = 48060


def ind(s, y, m=0, s3=0, mot='std'):
    S = max(s, s3)
    a = y + math.floor(min(11, max(0, m))) / 12
    if mot == 'fg' or a < 8 / 12:
        return 0.0
    i = S * (min(a, 10) / 4 + max(0, a - 10) / 3)
    return 2 * i if mot == 'inap' else i


def e(x, d=0):
    return f"{x:,.{d}f}".replace(',', ' ').replace('.', ',') + ' €'


def mois(a):
    return (min(a, 10) / 4 + max(0, a - 10) / 3)


def fm(x):
    return f"{x:.2f}".rstrip('0').rstrip('.').replace('.', ',')


# ---- tables ----
seni = [(0, 8, '8 mois'), (1, 0, '1 an'), (2, 0, '2 ans'), (5, 0, '5 ans'), (8, 0, '8 ans'), (10, 0, '10 ans'),
        (12, 6, '12 ans et 6 mois'), (15, 0, '15 ans'), (20, 0, '20 ans'), (25, 0, '25 ans'), (30, 0, '30 ans')]
rows_seni = [[lab, fm(mois(y + m / 12)) + ' mois', e(ind(2500, y, m))] for y, m, lab in seni]
sal = [2000, 2500, 3000, 4000, 5000]
yrs = [3, 5, 10, 20]
rows_grid = [[e(s)] + [e(ind(s, y)) for y in yrs] for s in sal]

EX1 = ind(2200, 3, 4)
EX2a, EX2b = ind(3000, 7), ind(3000, 7, 0, 3300)
EX3 = ind(4000, 15, 9)
EX4a, EX4b = ind(2600, 9, 11), ind(2600, 10, 1)
EX5a, EX5b = ind(2400, 6), ind(2400, 6, 0, 0, 'inap')
EX6 = ind(1900, 0, 7)
EX6b = ind(1900, 0, 9)
# salary at which the legal amount after 30 years reaches 2 PASS
S2P = 2 * PASS / mois(30)

form = '''<form class="card" id="form" onsubmit="return false"><h2>Vos données</h2><label class="f"><span>Motif de la rupture</span><select id="mot"><option value="std" selected>Licenciement (personnel ou économique) ou rupture conventionnelle</option><option value="inap">Inaptitude d’origine professionnelle (indemnité doublée)</option><option value="fg">Faute grave ou faute lourde</option></select></label><label class="f"><span>Moyenne brute des 12 derniers mois (€ par mois)</span><input id="s" inputmode="decimal" value="2800"><small>Total brut des 12 derniers mois ÷ 12, primes comprises.</small></label><label class="f"><span>Moyenne brute des 3 derniers mois (€ par mois, facultatif)</span><input id="s3" inputmode="decimal" value="0"><small>Laissez 0 si vous ne la connaissez pas. Une prime annuelle versée sur ces 3 mois ne compte que pour 3/12. Le calcul garde la plus élevée des deux moyennes.</small></label><label class="f"><span>Années d’ancienneté (à la fin du préavis)</span><input id="y" inputmode="decimal" value="12"></label><label class="f"><span>Mois complets en plus</span><input id="m" inputmode="decimal" value="6"><small>De 0 à 11. Les jours en plus ne comptent pas.</small></label></form>'''

calc = '''function calc(){const P=48060,mot=$('mot')?$('mot').value:'std',s12=num('s'),s3=$('s3')?num('s3'):0,S=Math.max(s12,s3),mo=Math.floor(Math.min(11,Math.max(0,num('m')))),a=Math.max(0,num('y'))+mo/12;
 if(mot==='fg')return big('Indemnité légale',eur(0),'pas d’indemnité de licenciement en cas de faute grave ou lourde')+'<p class="note">Si vous contestez la faute, c’est le conseil de prud’hommes qui tranche.</p>';
 if(a<8/12)return big('Indemnité légale',eur(0),'ancienneté inférieure à 8 mois')+'<p class="note">Vérifiez votre convention collective : elle peut prévoir mieux.</p>';
 const k=Math.min(a,10)/4+Math.max(0,a-10)/3,b=S*k,i=mot==='inap'?2*b:b;
 const rows=[['Salaire de référence retenu',eur(S,0)+(s3>s12?' (moyenne des 3 mois)':' (moyenne des 12 mois)')],['Ancienneté prise en compte',Math.floor(a)+' an(s) et '+mo+' mois'],['10 premières années (1/4 de mois par an)',eur(S*Math.min(a,10)/4,0)],['Au-delà de 10 ans (1/3 de mois par an)',eur(S*Math.max(0,a-10)/3,0)],['Soit en mois de salaire',k.toLocaleString('fr-FR',{maximumFractionDigits:2})+' mois'+(mot==='inap'?' × 2':'')]];
 if(mot==='inap')rows.push(['Indemnité spéciale (double du minimum légal)',eur(i,0),'t']);
 rows.push(['Impôt sur le revenu','exonéré (montant légal)','pos']);
 rows.push(['Cotisations sociales',i>10*P?'dues sur tout (au-delà de 10 PASS)':i>2*P?'dues sur '+eur(i-2*P,0)+' (au-delà de 2 PASS = '+eur(2*P,0)+')':'exonérées (sous 2 PASS = '+eur(2*P,0)+' en 2026)',i>2*P?'neg':'pos']);
 return big(mot==='inap'?'Indemnité spéciale minimale':'Indemnité légale minimale',eur(i,0),'pour '+Math.floor(a)+' an(s) et '+mo+' mois d’ancienneté')+kv(rows)+'<p class="note">Minimum prévu par le Code du travail. Votre convention collective ou votre contrat peut prévoir plus : c’est alors le montant le plus favorable qui s’applique.</p>'}'''

art = f'''
<h2 id="regle">La règle en 2026, avec un vrai chiffre</h2>
<p>Prenons quelqu’un payé 2 500 € brut par mois depuis 8 ans. Son indemnité minimale vaut 2 mois de salaire, soit <b>{e(ind(2500, 8))}</b>. Le calcul tient en une ligne : un quart de mois de salaire par année, donc 8 × 2 500 ÷ 4.</p>
<p>Après 10 ans, chaque année vaut un peu plus : un tiers de mois au lieu d’un quart. Ce barème est fixé par l’article R1234-2 du Code du travail. Il n’a pas bougé en 2026 et il ne dépend pas d’un taux revu chaque année : seuls votre salaire et votre ancienneté changent le résultat.</p>
{table(['Règle', 'Ce que dit le Code du travail'], [
    ['Qui y a droit', 'Salarié en CDI licencié, avec au moins 8 mois d’ancienneté ininterrompue chez le même employeur (L1234-9)'],
    ['Exclusions', 'Faute grave ou faute lourde'],
    ['Jusqu’à 10 ans', '1/4 de mois de salaire par année (R1234-2)'],
    ['À partir de 10 ans', '1/3 de mois de salaire par année'],
    ['Année pas finie', 'Comptée au prorata des mois complets (R1234-1)'],
    ['Salaire de référence', 'Le plus favorable : moyenne des 12 derniers mois ou des 3 derniers mois (R1234-4)'],
    ['Date qui compte', 'L’ancienneté à la fin du préavis, même si vous êtes dispensé de le faire'],
    ['Inaptitude d’origine professionnelle', 'Indemnité spéciale égale au double (L1226-14)'],
])}

<h2 id="exemples">Combien selon le salaire et l’ancienneté</h2>
<p>Les montants ci-dessous sortent de la formule du simulateur. Ce sont des minimums bruts : l’employeur ne peut pas payer moins, mais il peut payer plus.</p>
<div id="examples">{table(['Salaire de référence', '3 ans', '5 ans', '10 ans', '20 ans'], rows_grid)}</div>
<p>Le passage de 10 à 20 ans fait plus que doubler le chiffre. C’est normal : les dix années suivantes comptent chacune pour un tiers de mois, pas un quart.</p>
<h3>À 2 500 € brut, année par année</h3>
{table(['Ancienneté', 'Équivaut à', 'Indemnité minimale'], rows_seni)}
<p>Retenez ce repère : 10 ans d’ancienneté donnent 2,5 mois de salaire, 20 ans un peu moins de 6 mois, 30 ans un peu plus de 9 mois.</p>

<h2 id="cas">Cinq situations calculées pas à pas</h2>
<h3>Trois ans et quatre mois à 2 200 €</h3>
<p>L’ancienneté vaut 3 + 4/12, soit 3,33 ans. On fait 2 200 × 3,33 ÷ 4 et on obtient <b>{e(EX1)}</b>. Si le salarié avait 3 ans, 4 mois et 20 jours, le résultat serait le même : les jours qui ne font pas un mois complet ne comptent pas.</p>
<h3>Une augmentation récente et une prime de fin d’année</h3>
<p>Un technicien gagne 2 800 € pendant neuf mois, puis 3 200 € les trois derniers mois. En décembre, il touche une prime annuelle de 1 200 €. Il a 7 ans d’ancienneté.</p>
<p>Moyenne sur 12 mois : (9 × 2 800 + 3 × 3 200 + 1 200) ÷ 12 = 3 000 €. Moyenne sur 3 mois : la prime ne compte que pour 3/12, donc 300 €, et on obtient (3 × 3 200 + 300) ÷ 3 = 3 300 €. On garde 3 300 €. L’indemnité passe de {e(EX2a)} à <b>{e(EX2b)}</b>. Sans le deuxième calcul, il perdait {e(EX2b - EX2a)}.</p>
<p>L’erreur inverse arrive aussi : compter la prime entière dans les trois derniers mois. Elle gonfle la moyenne, et l’employeur la corrigera.</p>
<h3>Quinze ans et neuf mois à 4 000 €</h3>
<p>Les 10 premières années donnent 4 000 × 10 ÷ 4 = 10 000 €. Les 5 ans et 9 mois suivants donnent 4 000 × 5,75 ÷ 3 = {e(4000 * 5.75 / 3)}. Total : <b>{e(EX3)}</b>.</p>
<h3>Le préavis qui fait franchir les 10 ans</h3>
<p>Une salariée payée 2 600 € reçoit sa lettre à 9 ans et 11 mois de maison. Elle a droit à 2 mois de préavis, puisqu’elle a plus de 2 ans d’ancienneté. Son ancienneté se mesure à la fin de ce préavis : 10 ans et 1 mois. Elle touche {e(EX4b)} au lieu de {e(EX4a)}. Si l’employeur la dispense de préavis, il lui verse une indemnité compensatrice de préavis, et l’ancienneté reste calculée à la date où le préavis se serait terminé.</p>
<h3>Inaptitude après un accident du travail</h3>
<p>Un cariste payé 2 400 € depuis 6 ans est déclaré inapte après un accident du travail, et aucun reclassement n’est possible. L’indemnité normale serait de {e(EX5a)}. Comme l’inaptitude est d’origine professionnelle, la loi la double : <b>{e(EX5b)}</b>. Le doublement tombe si le salarié refuse un reclassement de façon abusive. Une convention collective plus généreuse peut aussi s’appliquer à la place.</p>

<h2 id="salaire">Le salaire de référence, sans se tromper</h2>
<p>On part du brut, pas du net : la ligne « salaire brut » de vos bulletins de paie. On additionne les 12 derniers mois avant la notification du licenciement, primes comprises, et on divise par 12. Si vous avez moins d’un an dans l’entreprise, on fait la moyenne de tous vos mois.</p>
<p>Ensuite on refait le calcul sur les 3 derniers mois. Une prime annuelle ou exceptionnelle versée pendant ces 3 mois n’entre que pour sa part : un quart d’une prime annuelle, puisque 3 mois font un quart d’année. On garde la moyenne la plus haute. Le simulateur le fait si vous remplissez les deux cases.</p>
<p>Un 13e mois est une prime annuelle comme les autres. Sur 12 mois, il compte en entier. Sur 3 mois, seulement pour 3/12.</p>

<h2 id="anciennete">Comment compter l’ancienneté</h2>
<p>Il faut 8 mois d’ancienneté sans interruption chez le même employeur, appréciés à la date où le licenciement vous est notifié. À 7 mois, l’indemnité légale est nulle. À 9 mois avec 1 900 € de salaire, elle vaut {e(EX6b)}.</p>
<p>Pour le montant, en revanche, on compte jusqu’à la fin du préavis. Le préavis légal est d’1 mois entre 6 mois et 2 ans d’ancienneté, et de 2 mois au-delà de 2 ans, sauf si la convention collective ou le contrat prévoit mieux. Ces mois de préavis entrent dans le calcul.</p>
<p>Pour les périodes d’arrêt maladie ou de congé parental, la règle dépend de la nature de l’absence et de votre convention collective. Notre simulateur ne les retire pas : si vous avez eu une longue absence, comptez-la avec votre service RH ou un conseiller.</p>

<h2 id="autres">Les cas où le montant change</h2>
<h3>Licenciement économique</h3>
<p>Le calcul est le même que pour un licenciement pour motif personnel. Ce qui peut changer, ce sont les mesures en plus : un plan de sauvegarde de l’emploi (PSE) peut prévoir des indemnités supra-légales, c’est-à-dire au-dessus du minimum de la loi.</p>
<h3>Rupture conventionnelle</h3>
<p>L’indemnité spécifique de rupture conventionnelle ne peut pas être inférieure à l’indemnité légale de licenciement. Vous pouvez donc utiliser ce simulateur pour connaître le plancher, puis négocier au-dessus. Pour le régime fiscal et l’effet sur le chômage, voyez notre <a href="/fr/indemnite-rupture-conventionnelle.html">simulateur de rupture conventionnelle</a>.</p>
<h3>Convention collective ou contrat plus favorable</h3>
<p>Beaucoup de conventions collectives prévoient une indemnité conventionnelle plus élevée, surtout pour les cadres. Les deux ne s’additionnent pas : on vous verse la plus favorable. Faites les deux calculs. Votre convention figure sur vos bulletins de paie, et son texte se consulte sur Légifrance ou sur le Code du travail numérique.</p>
<h3>Faute grave ou faute lourde</h3>
<p>Pas d’indemnité de licenciement, ni de préavis. Si vous estimez que la faute n’existe pas, c’est au conseil de prud’hommes de trancher. Un juge qui écarte la faute grave fait revenir le droit à l’indemnité.</p>
<h3>Licenciement sans cause réelle et sérieuse</h3>
<p>Ici on parle d’autre chose : des dommages et intérêts accordés par le juge, encadrés par le « barème Macron » de l’article L1235-3. Dans une entreprise de 11 salariés ou plus, ils vont par exemple de 3 à 6 mois de salaire brut à 5 ans d’ancienneté, et plafonnent à 20 mois à partir de 29 ans. Ces dommages et intérêts s’ajoutent à l’indemnité légale : le juge ne peut pas la déduire.</p>

<h2 id="impots">Impôt, cotisations et plafond de la Sécurité sociale 2026</h2>
<p>Le montant légal ou conventionnel de l’indemnité de licenciement n’est pas imposable. Vous n’avez rien à ajouter à votre déclaration de revenus pour cette part. Ce qui dépasse ce montant est exonéré jusqu’au plus élevé de deux montants : deux fois votre rémunération brute de l’année civile précédente, ou la moitié de l’indemnité. Ces deux limites sont plafonnées à 6 fois le plafond annuel de la Sécurité sociale (PASS).</p>
<p>Le PASS est un montant fixé chaque année par arrêté. En 2026, il vaut <b>48 060 €</b> par an (4 005 € par mois). Cela donne :</p>
{table(['Seuil', 'Montant 2026', 'À quoi il sert'], [
    ['2 PASS', e(2 * PASS), 'Plafond de l’exonération de cotisations sociales'],
    ['6 PASS', e(6 * PASS), 'Plafond de l’exonération d’impôt pour la part au-delà du minimum'],
    ['10 PASS', e(10 * PASS), 'Au-dessus, cotisations et CSG-CRDS sur la totalité'],
])}
<p>Pour les cotisations sociales, l’exonération suit les mêmes règles mais s’arrête à 2 PASS. La CSG et la CRDS ne sont pas dues sur le montant légal ou conventionnel, dans la limite de la part exonérée de cotisations. Pour la plupart des salariés, le minimum légal reste donc entièrement net de prélèvements : il faudrait par exemple gagner plus de {e(S2P)} brut par mois avec 30 ans d’ancienneté pour que l’indemnité légale dépasse 2 PASS.</p>
<p>Pour l’impôt, c’est le PASS en vigueur à la date du versement qui compte. Une indemnité payée en janvier 2027 suivra donc le plafond 2027, pas celui de 2026.</p>

<h2 id="conseils">Ce qu’on vérifie avant de signer le solde de tout compte</h2>
<p>Comparez la ligne « indemnité de licenciement » de votre dernier bulletin avec le résultat du simulateur. Si elle est plus basse, demandez le détail du calcul par écrit. Les écarts viennent presque toujours de trois choses : un préavis oublié dans l’ancienneté, une moyenne sur 3 mois jamais calculée, ou une convention collective ignorée.</p>
<p>Posez la question avant de signer, pas après : c’est plus simple pour tout le monde. Si le dialogue bloque, le service de renseignement en droit du travail de la DREETS de votre région peut vous aider à relire le calcul.</p>
'''

FAQ = [
    ('Comment calculer son indemnité de licenciement en 2026 ?', 'Multipliez votre salaire brut de référence par 1/4 pour chaque année jusqu’à 10 ans, puis par 1/3 pour chaque année au-delà. Avec 2 500 € et 8 ans : 2 500 × 8 ÷ 4 = 5 000 €.'),
    ('Combien de mois de salaire pour 10 ans d’ancienneté ?', '2,5 mois de salaire brut. À 3 000 € par mois, cela fait 7 500 €.'),
    ('Combien touche-t-on après 20 ans d’ancienneté ?', f'Environ 5,83 mois de salaire : 2,5 mois pour les 10 premières années et 3,33 mois pour les 10 suivantes. À 2 500 € brut, c’est {e(ind(2500, 20))}.'),
    ('Quelle indemnité de licenciement pour 1 an d’ancienneté ?', 'Un quart de mois de salaire brut. À 2 000 €, cela fait 500 €.'),
    ('Faut-il 8 mois ou 1 an d’ancienneté pour toucher l’indemnité ?', 'Il faut 8 mois d’ancienneté ininterrompue chez le même employeur à la date de la notification du licenciement.'),
    ('L’indemnité de licenciement est-elle imposable ?', 'Non pour le montant légal ou conventionnel. La part au-dessus peut aussi être exonérée, jusqu’au plus élevé de deux fois votre rémunération brute de l’année précédente ou de la moitié de l’indemnité, dans la limite de 6 PASS, soit 288 360 € en 2026.'),
    ('Le préavis compte-t-il dans l’ancienneté ?', 'Oui. L’ancienneté retenue est celle acquise à la fin du préavis, même si vous êtes dispensé de l’effectuer.'),
    ('Prend-on le salaire brut ou net ?', 'Le brut. C’est la moyenne brute des 12 derniers mois ou des 3 derniers mois, selon ce qui vous est le plus favorable.'),
    ('A-t-on droit à une indemnité en cas de faute grave ?', 'Non. La faute grave ou lourde prive de l’indemnité de licenciement et aussi du préavis. Si vous contestez la faute, le conseil de prud’hommes peut requalifier le licenciement.'),
    ('Rupture conventionnelle et licenciement : le minimum est-il le même ?', 'Oui. L’indemnité de rupture conventionnelle ne peut pas être inférieure à l’indemnité légale de licenciement.'),
    ('Quelle indemnité en cas d’inaptitude ?', 'Si l’inaptitude vient d’un accident du travail ou d’une maladie professionnelle, l’indemnité spéciale vaut le double de l’indemnité légale, sauf convention plus favorable.'),
]

art += '<h2 id="faq" style="margin-top:22px">Questions fréquentes</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (vérifiées le {CHK}) : <a href="https://code.travail.gouv.fr/code-du-travail/r1234-2" rel="nofollow">Code du travail, art. R1234-2</a> ; <a href="https://code.travail.gouv.fr/code-du-travail/r1234-1" rel="nofollow">art. R1234-1</a> ; <a href="https://code.travail.gouv.fr/code-du-travail/r1234-4" rel="nofollow">art. R1234-4</a> ; <a href="https://code.travail.gouv.fr/code-du-travail/l1234-9" rel="nofollow">art. L1234-9</a> ; <a href="https://code.travail.gouv.fr/code-du-travail/l1234-1" rel="nofollow">art. L1234-1</a> ; <a href="https://code.travail.gouv.fr/code-du-travail/l1226-14" rel="nofollow">art. L1226-14</a> ; <a href="https://code.travail.gouv.fr/code-du-travail/l1235-3" rel="nofollow">art. L1235-3</a> ; <a href="https://code.travail.gouv.fr/fiche-ministere-travail/lindemnite-legale-de-licenciement" rel="nofollow">Ministère du Travail – L’indemnité légale de licenciement</a> ; <a href="https://bofip.impots.gouv.fr/bofip/4935-PGP" rel="nofollow">BOFiP – BOI-RSA-CHAMP-20-40-10-30</a> ; <a href="https://www.urssaf.fr/accueil/employeur/embaucher-gerer-salaries/gerer-fin-relation-travail/licenciement-motif-personnel.html" rel="nofollow">Urssaf – indemnité de licenciement pour motif personnel</a> ; <a href="https://www.urssaf.fr/accueil/employeur/embaucher-gerer-salaries/gerer-fin-relation-travail/rupture-conventionnelle.html" rel="nofollow">Urssaf – rupture conventionnelle</a> ; <a href="https://legislation.lassuranceretraite.fr/Pdf/circulaire_cnav_2026_01_05012026.pdf" rel="nofollow">Cnav – circulaire 2026-01, plafond de la Sécurité sociale 2026</a>. Simulation indicative calculée avec la formule de ce simulateur ; elle ne remplace pas votre convention collective.</p>'''

TITLE = 'Indemnité de licenciement 2026 : calcul, ancienneté, exemples'
DESC = 'Indemnité légale de licenciement 2026 : 1/4 de mois par an jusqu’à 10 ans, 1/3 au-delà, dès 8 mois. Exemples chiffrés, salaire de référence, impôt et PASS.'

if __name__ == '__main__':
    print(rows_grid, rows_seni, EX1, EX2a, EX2b, EX3, EX4a, EX4b, EX5a, EX5b, EX6, EX6b, S2P, sep='\n')
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    add_top(out, [('Par', 'Calculatrices Hong Life'), ('Vérifié le', CHK), ('Sources', 'Code du travail, BOFiP, Urssaf, Cnav')],
            [('form', 'Simulateur'), ('regle', 'La règle en 2026'), ('exemples', 'Montants par salaire'), ('cas', 'Cinq cas pas à pas'),
             ('salaire', 'Salaire de référence'), ('anciennete', 'Ancienneté'), ('autres', 'Quand le montant change'),
             ('impots', 'Impôt et cotisations'), ('conseils', 'Avant de signer'), ('faq', 'Questions fréquentes')],
            'Sur cette page', ('#examples', 'fr'))
    print(out)
