"""Belgique – Calcul pécule de vacances employé, enrichi le 17 décembre 2026.
Formule du calculateur (inchangée) : double pécule brut = salaire mensuel brut × 92 % × mois prestés ÷ 12 (ids m, n conservés).
Ajout au calcul (vérifié ONSS, instructions administratives 2026/4) : cotisation personnelle spéciale de 13,07 % sur
85/92 du double pécule brut, et montant après ONSS (avant précompte). Le précompte professionnel n'est pas calculé.
Aucune autre page n'utilise ce calcul (grep « Double pécule de vacances (brut) » dans /tmp/hl_orig : seule cette page).
Exemple croisé dans Playwright : 3 500 € × 12 mois → 3 220,00 € (#out).

Sources officielles consultées le 17/12/2026 :
- socialsecurity.be (citoyen) « Vacances annuelles » : 20 jours (régime 5 jours) / 24 jours (régime 6 jours) = 4 semaines ;
  année d'exercice = année qui précède l'année de vacances ; double pécule employé = 1/12 de 92 % de la rémunération brute
  du mois pendant lequel on prend ses vacances (par mois presté) ; ouvriers payés par l'ONVA ou une caisse spéciale entre
  le 2 mai et le 30 juin ; fin de contrat : solde de l'année en cours + pécules anticipés pour l'année suivante ;
  vacances jeunes (< 25 ans, ≥ 1 mois) et seniors (> 50 ans) : allocation ONEM 65 % du salaire plafonné.
- ONSS, instructions administratives DmfA 2026/4, « Pécule de vacances » : double pécule légal = 92 % du salaire mensuel
  normal ; cotisation personnelle spéciale 13,07 % sauf partie correspondant à la rémunération à partir du 3e jour de
  la 4e semaine ; base = brut × 85/92 ; pécule de sortie = 15,34 % du salaire brut (7,67 % simple + 7,67 % double) ;
  exemples officiels 6/12 × 92 % × 2 800 = 1 288 € et 7,67 % × 40 000 = 3 068 € ; ouvriers : rémunération majorée
  de 8 % dans la déclaration ONSS.
- ONSS, instructions administratives 2019/2 (version APL) : pécule ouvrier calculé à 15,38 % sur le salaire à 108 %.
Laissé de côté (non vérifiable sur source officielle aujourd'hui ; fin.belgium.be et les pages Securex/Partena ne sont pas
des sources acceptées) : barème du précompte professionnel sur le double pécule (taux spéciaux), liste détaillée et
limites des jours assimilés (maladie, chômage…), vacances européennes, cotisation de solidarité 1 %, date légale de
paiement du double pécule employé, hausse de cotisation ouvriers au 1/10/2026 (seulement sources privées).
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/be/calcul-pecule-vacances.html'
CHK = '17 décembre 2026'
ONSS = 0.1307


def e(x, d=2):
    s = f"{x:,.{d}f}".replace(',', ' ').replace('.', ',')
    return s + ' €'


def dp(m, n=12):
    return m * .92 * n / 12


def onss(d):
    return d * 85 / 92 * ONSS


# Tableau 1 : année complète
SAL = [2000, 2500, 3000, 3500, 4000, 4500, 5000, 6000]
t1 = [[e(m, 0), e(dp(m)), e(onss(dp(m))), e(dp(m) - onss(dp(m)))] for m in SAL]

# Tableau 2 : mois prestés, 3 500 €
t2 = [[str(n), e(dp(3500, n)), e(onss(dp(3500, n))), e(dp(3500, n) - onss(dp(3500, n)))] for n in (1, 3, 6, 9, 12)]

A = dp(3500); A_o = onss(A)
B = dp(2800, 6); B_o = onss(B)
C = dp(3000, 9)
R_old = dp(3000); R_new = dp(3200)
S = 9 * 3500 * .1534; S_half = 9 * 3500 * .0767
OUV = 30000 * 1.08 * .1538
assert round(A, 2) == 3220 and round(B, 2) == 1288 and round(40000 * .0767, 2) == 3068
assert round(A_o, 2) == round(3500 * .85 * .1307, 2)

ex_rows = [
    ['Employée à temps plein toute l’année 2025', '3 500 €', '12', e(A), e(A_o), e(A - A_o)],
    ['Engagé le 1er juillet 2025', '2 800 €', '6', e(B), e(B_o), e(B - B_o)],
    ['Engagée le 1er avril 2025', '3 000 €', '9', e(C), e(onss(C)), e(C - onss(C))],
    ['Augmentation : 3 000 € en 2025, 3 200 € en 2026', '3 200 €', '12', e(R_new), e(onss(R_new)), e(R_new - onss(R_new))],
]

FAQ = [
    ('Comment calculer son double pécule de vacances ?',
     f'Multipliez votre salaire mensuel brut par 92 %, puis par le nombre de mois prestés l’année précédente divisé par 12. Avec 3 500 € bruts et une année complète : 3 500 × 0,92 = <b>{e(A)}</b> bruts.'),
    ('Combien reste-t-il en net sur le double pécule ?',
     f'L’ONSS retient 13,07 % sur 85/92 du montant brut. Pour 3 220 € bruts, cela fait {e(A_o)}, il reste {e(A - A_o)}. Ensuite, l’employeur retient le précompte professionnel à un taux spécial qui dépend de votre salaire annuel ; ce calculateur ne le déduit pas.'),
    ('Pourquoi 92 % et pas 100 % ?',
     'C’est le taux légal du double pécule des employés. Il ne remplace pas votre salaire : pendant vos jours de vacances, vous touchez déjà votre salaire normal (le simple pécule). Le double pécule est un supplément.'),
    ('Qu’est-ce que le simple pécule ?',
     'C’est simplement votre salaire normal pour les jours de vacances. Pour un employé, l’employeur continue à payer la rémunération du mois comme si vous travailliez. Sur votre fiche de paie, il ne se voit souvent pas comme une ligne à part.'),
    ('Sur quelle année est calculé le pécule 2026 ?',
     'Sur l’année d’exercice 2025, l’année qui précède l’année de vacances. Les mois prestés (et assimilés) en 2025 fixent le droit ; le montant se calcule sur la rémunération du mois où vous prenez vos vacances en 2026.'),
    ('Je n’ai travaillé que 6 mois l’an dernier, combien vais-je recevoir ?',
     f'La moitié d’un double pécule complet. Avec 2 800 € bruts : 2 800 × 92 % × 6 ÷ 12 = {e(B)}. L’ONSS donne exactement cet exemple dans ses instructions.'),
    ('Que reçois-je si je quitte mon employeur ?',
     f'Un pécule de sortie de 15,34 % des salaires bruts gagnés (7,67 % de simple et 7,67 % de double pécule). Pour 9 mois à 3 500 € en 2026, cela fait {e(S)}. Il s’agit d’une avance sur vos vacances de l’année suivante.'),
    ('Les ouvriers ont-ils aussi 92 % ?',
     'Non. Les ouvriers reçoivent leur pécule de l’ONVA ou d’une caisse de vacances, pas de l’employeur. Il est calculé sur le salaire brut de l’année précédente porté à 108 %, et versé entre le 2 mai et le 30 juin.'),
    ('Combien de jours de vacances légales en Belgique ?',
     '4 semaines pour une année complète : 20 jours dans un régime de 5 jours par semaine, 24 jours dans un régime de 6 jours. Une convention sectorielle ou votre contrat peut en prévoir davantage.'),
    ('J’ai commencé à travailler cette année : ai-je droit à des vacances ?',
     'Le droit légal dépend de l’année précédente, donc il est incomplet. Les jeunes de moins de 25 ans (vacances jeunes) et les plus de 50 ans qui reprennent le travail (vacances seniors) peuvent compléter avec une allocation de l’ONEM égale à 65 % du salaire plafonné.'),
]

ART = f'''
<p>Un employé reçoit un double pécule de vacances égal à <b>92 %</b> de son salaire mensuel brut pour une année complète de travail l’année précédente. Avec 3 500 € bruts, cela donne 3 220 € bruts, et environ {e(A - A_o)} après la cotisation ONSS, avant précompte. Si vous n’avez pas travaillé toute l’année, on prend un douzième par mois presté.</p>

<h2 id="mots">Simple pécule, double pécule : de quoi parle-t-on ?</h2>
<p>En Belgique, le mot « pécule de vacances » cache deux montants. Le <i>simple pécule</i>, c’est votre salaire normal pendant les jours de congé. Rien de spécial : vous partez deux semaines en août, votre salaire d’août tombe comme d’habitude.</p>
<p>Le <i>double pécule</i>, lui, est un vrai supplément. C’est celui que les gens attendent et qu’on voit sur la fiche de paie avant l’été. Pour un employé, c’est l’employeur qui le paie lui-même. Pour un ouvrier, c’est une caisse de vacances, avec d’autres règles (voir plus bas).</p>
<p>Deux autres termes reviennent souvent. L’<i>année d’exercice</i> est l’année où vous avez travaillé et « gagné » vos vacances : pour les vacances 2026, c’est 2025. L’<i>année de vacances</i> est celle où vous les prenez et touchez le pécule, donc 2026.</p>

<h2 id="tableau">Double pécule selon le salaire</h2>
<p>Ce tableau suppose une année d’exercice complète (12 mois). La retenue ONSS est la cotisation personnelle de 13,07 %, calculée sur 85/92 du montant brut. La dernière colonne n’est pas encore le net en banque : le précompte professionnel vient encore en déduction.</p>
{table(['Salaire mensuel brut', 'Double pécule brut', 'Cotisation ONSS', 'Après ONSS (avant précompte)'], t1)}
<p>Un repère simple : avant précompte, il vous reste à peu près 88 % du double pécule brut. La cotisation ONSS ne prend que 13,07 % de 85/92, soit un peu plus de 12 % du montant total.</p>

<h2 id="mois">Si vous n’avez pas travaillé toute l’année</h2>
<p>Le double pécule se calcule par mois. La règle officielle parle d’un douzième de 92 % de la rémunération brute par mois presté. Voici ce que ça donne pour un salaire de 3 500 € bruts :</p>
{table(['Mois prestés en 2025', 'Double pécule brut', 'Cotisation ONSS', 'Après ONSS'], t2)}
<p>Les mois « prestés » ne sont pas seulement ceux où vous étiez au bureau. Certains jours d’absence sont <i>assimilés</i> à du travail : ils comptent comme si vous aviez travaillé. La liste de ces absences assimilées et leurs limites sont tenues par l’ONVA ; en cas de doute, comparez avec votre fiche de paie et posez la question au secrétariat social de votre employeur.</p>

<h2 id="exemples">Quatre situations calculées</h2>
<div id="ex-table">{table(['Situation', 'Salaire du mois de vacances', 'Mois en 2025', 'Double pécule brut', 'ONSS', 'Après ONSS'], ex_rows)}</div>
<h3>Une année complète</h3>
<p>Julie est employée administrative à Namur, à temps plein depuis 2021. Elle gagne 3 500 € bruts par mois. Pour 2026, son double pécule brut vaut 3 500 × 0,92 = <b>{e(A)}</b>. L’ONSS retient 3 220 × 85/92 × 13,07 % = {e(A_o)}. Il reste {e(A - A_o)} avant le précompte.</p>
<h3>Un premier emploi au milieu de l’année</h3>
<p>Tom a signé son premier contrat d’employé le 1er juillet 2025, à 2 800 € bruts. Il a donc 6 mois d’exercice. Son double pécule 2026 : 2 800 × 0,92 × 6 ÷ 12 = <b>{e(B)}</b>. C’est d’ailleurs le chiffre que l’ONSS prend comme exemple dans ses instructions aux employeurs. Ses jours de congé légaux sont, eux aussi, réduits de moitié ; s’il a moins de 25 ans, il peut demander des vacances jeunes pour compléter.</p>
<h3>Une augmentation entre-temps</h3>
<p>Sofia gagnait 3 000 € en 2025 et 3 200 € depuis janvier 2026. Le double pécule se calcule sur la rémunération du mois où elle prend ses vacances, donc sur 3 200 € : {e(R_new)} au lieu de {e(R_old)}. Une augmentation reçue avant l’été profite donc déjà au pécule de l’année.</p>
<h3>Neuf mois en 2025</h3>
<p>Karim a été engagé le 1er avril 2025 à 3 000 €. Avec 9 mois, il reçoit 3 000 × 0,92 × 9 ÷ 12 = {e(C)} bruts. Pour les trois premiers mois de 2025, son employeur actuel ne lui doit rien : il ne paie que les mois prestés chez lui ou assimilés.</p>

<h2 id="sortie">Le pécule de sortie quand vous quittez votre employeur</h2>
<p>Quand un contrat d’employé se termine, l’employeur paie un <i>pécule de sortie</i> : <b>15,34 %</b> des salaires bruts gagnés chez lui, moitié en simple pécule (7,67 %) et moitié en double pécule (7,67 %). Il paie aussi ce qui reste dû pour l’année en cours, si vous n’avez pas encore tout reçu.</p>
<p>Exemple : Lina quitte son poste le 30 septembre 2026 après 9 mois à 3 500 € bruts, soit 31 500 € gagnés en 2026. Son pécule de sortie vaut 31 500 × 15,34 % = <b>{e(S)}</b>, dont {e(S_half)} de double pécule. Ce montant est une avance sur ses vacances de 2027. Chez son nouvel employeur, elle aura des jours de congé en 2027, mais le pécule de ces jours a déjà été payé par l’ancien. Demandez votre attestation de vacances à votre départ et transmettez-la au nouvel employeur.</p>
<p>Beaucoup de gens sont surpris par ce montant sur leur dernière fiche de paie, puis par un salaire plus maigre pendant leurs congés l’année suivante. C’est normal : l’argent est simplement arrivé plus tôt. Gardez-en une partie de côté.</p>

<h2 id="ouvriers">Et les ouvriers ?</h2>
<p>Pour un ouvrier, tout passe par une caisse de vacances : l’ONVA ou une caisse spéciale propre au secteur. L’employeur ne verse pas lui-même le pécule ; il paie des cotisations, et la caisse paie l’ouvrier entre le 2 mai et le 30 juin. Le calcul part du salaire brut de l’année précédente porté à 108 %, et le pécule brut en représente 15,38 %. Pour 30 000 € bruts en 2025 : 30 000 × 1,08 × 15,38 % = {e(OUV)} bruts, qui couvrent à la fois les jours de congé et le supplément.</p>
<p>Ce calculateur ne vaut donc pas pour les ouvriers. Si vous êtes ouvrier, c’est votre compte auprès de la caisse de vacances qui fait foi.</p>

<h2 id="impots">Précompte et impôt : ce qui n’est pas dans le calcul</h2>
<p>Le double pécule n’est pas taxé comme un salaire mensuel. Le SPF Finances prévoit un taux spécial de précompte professionnel pour les pécules de vacances, qui dépend de votre rémunération annuelle. Ce taux peut être assez élevé, si bien que le montant viré sur votre compte surprend parfois. Ce n’est qu’une avance d’impôt : l’impôt réel est fixé dans votre déclaration fiscale, où le pécule s’ajoute simplement à vos autres revenus professionnels.</p>
<p>Notre avis : regardez la ligne « après ONSS » comme un plafond, pas comme ce que vous recevrez. La fiche de paie du mois où le double pécule est versé donnera le chiffre exact.</p>

<h2 id="pieges">Erreurs fréquentes</h2>
<ul>
<li><b>Compter 92 % du salaire annuel.</b> Le taux s’applique à un salaire mensuel, pas annuel : 3 500 € par mois donnent 3 220 €, pas 38 640 €.</li>
<li><b>Oublier les mois de l’année d’avant.</b> Le pécule 2026 dépend de 2025. Un nouveau travailleur reçoit peu en 2026, même s’il gagne bien sa vie aujourd’hui.</li>
<li><b>Confondre employé et ouvrier.</b> Le statut écrit dans le contrat décide qui paie et comment on calcule.</li>
<li><b>Croire que le pécule de sortie est un bonus.</b> C’est une avance sur l’année suivante.</li>
</ul>
<p>Temps partiel, primes variables, commissions : ces situations ont leurs propres règles de calcul. Le calculateur part d’un salaire mensuel fixe ; pour le reste, votre secrétariat social reste la bonne adresse.</p>

<h2 id="faq" style="margin-top:22px">Questions fréquentes</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note"><b>À titre indicatif uniquement.</b> Le montant exact figure sur votre fiche de paie ; en cas de doute, adressez-vous à votre employeur, à votre secrétariat social ou à l’ONVA.</p>
<p class="note" style="overflow-wrap:anywhere">Sources (consultées le {CHK}) : <a href="https://www.socialsecurity.be/citizen/fr/conges-credit-temps-et-interruption-de-carriere/vacances-annuelles" rel="nofollow">Sécurité sociale (socialsecurity.be) – Vacances annuelles</a> ; <a href="https://www.socialsecurity.be/employer/instructions/dmfa/fr/latest/instructions/salary/particularcases/holidaypay.html" rel="nofollow">ONSS – Instructions administratives 2026/4, pécule de vacances (92 %, 13,07 % sur 85/92, pécule de sortie 15,34 %)</a> ; <a href="https://www.socialsecurity.be/employer/instructions/dmfappl/fr/latest/instructions/salary/particularcases/holidaypay.html" rel="nofollow">ONSS – Instructions administratives, pécule des ouvriers (15,38 %, 108 %)</a>. Les exemples sont calculés avec la formule de ce calculateur.</p>'''

CALC = r'''function calc(){const m=num('m'),n=Math.min(12,Math.max(0,num('n'))),d=m*.92*n/12,o=d*85/92*.1307;
 return big('Double pécule de vacances (brut)',mf(d,2),n+' mois sur 12')+kv([['Taux',pc(.92,0)+' du salaire mensuel'],['Cotisation ONSS (13,07 % sur 85/92)','− '+mf(o,2)],['Après ONSS, avant précompte',mf(d-o,2),'t'],['Simple pécule (salaire pendant les vacances)','salaire normal']])+'<p class="note">Le précompte professionnel (taux spécial) n’est pas déduit. Employés uniquement ; les ouvriers sont payés par leur caisse de vacances.</p>'}
'''

out = build(P, 'Calcul pécule de vacances employé Belgique 2026 – double pécule 92 %',
            'Double pécule de vacances employé 2026 : 92 % du salaire mensuel brut (3 500 € → 3 220 €), au prorata des mois. ONSS 13,07 %, pécule de sortie 15,34 %.',
            ART, FAQ, calc=CALC)
add_top(out, [('Par', 'Hong Life Calculators'), ('Vérifié le', CHK), ('Sources', 'ONSS, socialsecurity.be')],
        [('form', 'Calculateur'), ('mots', 'Simple et double pécule'), ('tableau', 'Selon le salaire'), ('mois', 'Année incomplète'),
         ('exemples', 'Quatre situations'), ('sortie', 'Pécule de sortie'), ('ouvriers', 'Ouvriers'), ('impots', 'Précompte et impôt'),
         ('pieges', 'Erreurs fréquentes'), ('faq', 'Questions fréquentes')],
        'Sur cette page', views=('#ex-table', 'fr'))
print(out)
print(A, A_o, B, B_o, C, R_old, R_new, S, S_half, OUV)
