"""/be/calcul-salaire-minimum.html (2026-12-18) — français (Belgique), montants 1 234,56 €.

Formule d'origine : mensuel = RMMMG × heures ÷ heures temps plein ; horaire = RMMMG × 3 ÷ (13 × heures temps plein).
Formule correcte (c'est celle du SPF Emploi : 2 233,61 € → 13,5644 €/h à 38 h), mais le montant était PÉRIMÉ :
R = 2 189,81 € (1/4/2026) alors que le RMMMG vaut 2 233,61 € depuis le 1/7/2026 (indexation après dépassement de
l'indice-pivot en juin 2026). Corrigé. Calcul seulement dans cette page (grep « R=2189.81 » dans /tmp/hl_orig :
seule cette page ; /be/index.html ne contient que le titre du lien). Aucune page /fr/ ne l'utilise. Pas de patch.
Calculateur étendu (ids h, f conservés) :
  - #p période : depuis le 1/7/2026 (2 233,61) · 1/4–30/6/2026 (2 189,81) · 1/1–31/3/2026 (2 154,11).
  - #a âge / statut : 18 ans et plus (100 %) ou contrat d'étudiant 20/19/18/17/16 ans (90/85/79/73/67 %).
  - ONSS travailleur 13,07 % et bonus à l'emploi employé (volet A 127,54 € + volet B 171,99 €, × fraction
    d'occupation arrondie à 2 décimales, plafonné aux cotisations dues) → montant après ONSS (avant précompte),
    uniquement pour la période actuelle et les 18 ans et plus (les montants du bonus avant juillet ne sont pas vérifiés).
  Défaut 38/38 → 2 233,61 € ; horaire 13,56 € ; ONSS 291,93 € entièrement compensé (Playwright #out identique).

Sources officielles consultées le 18/12/2026 :
- SPF Emploi, « Conditions de travail à respecter en cas de détachement – Rémunération » : « Depuis le 1er juillet 2026,
  [le revenu minimum mensuel moyen fixé au niveau interprofessionnel] s'élève à 2.233,61 € pour les travailleurs de
  18 ans et plus. »
- SPF Emploi, « Contrat d'occupation d'étudiants » : tableau en vigueur depuis le 1/7/2026 : 21 ans 100 % 2 233,61 €
  (13,5644 €/h à 38 h) ; 20 ans 90 % 2 010,25 € ; 19 ans 85 % 1 898,57 € ; 18 ans 79 % 1 764,55 € ; 17 ans 73 %
  1 630,54 € ; 16 ans 67 % 1 496,52 €. S'applique s'il n'y a pas de CCT sectorielle plus favorable.
- CNT, communiqué du 24/3/2026 (CCT n° 43/18) : + 35 € bruts au 1/4/2026, indexé = 35,70 €, RMMMG 2 189,81 €.
- CNT, CCT n° 43 version coordonnée (mai 2026) : art. 1 travailleurs de 18 ans et plus ; étudiants de 18, 19 et 20
  ans sous contrat d'étudiant exclus (CCT n° 50) ; art. 3 lié à l'indice des prix (indice décembre 2025).
- CNT, tableau des montants CCT au 01.01.2026 : 1.806,16 (1/4/2022) … 2.029,88 (1/4/2024), 2.070,48 (1/5/2024),
  2.111,89 (1/2/2025), 2.154,11 (1/1/2026).
- Bureau fédéral du Plan, prévisions d'inflation (1/12/2026) : indice-pivot 100,28 dépassé en juin 2026 ; indice-pivot
  suivant 102,29 attendu en décembre 2026 (prévision).
- ONSS, instructions administratives 2026/4, « Bonus à l'emploi » : employés, au 1/7/2026, volet A 127,54 € si
  S ≤ 2 937,93 € ; volet B 171,99 € si S ≤ 2 300,62 € ; temps partiel P = (H/U) × R arrondi à 2 décimales ; réduction
  plafonnée aux cotisations personnelles dues ; maximum 3 594,36 € par année civile.
- ONSS (via be_pecule_vacances.py, vérifié 17/12/2026) : cotisation personnelle 13,07 %.
Laissés de côté (pas de source officielle lisible aujourd'hui) : montant exigé pour le regroupement familial (pages
dofi.ibz.be bloquées par un captcha), SMIC français 2026 (pages service-public/Insee/Légifrance non lisibles),
précompte professionnel et bonus à l'emploi fiscal sur le salaire minimum, barème du bonus ouvriers (base de référence
à 108 % incertaine), barèmes sectoriels (CP 200 etc.), plafond de 650 heures étudiant et cotisation de solidarité.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/be/calcul-salaire-minimum.html'
CHK = '18 décembre 2026'
R = 2233.61
PER = {'jul': 2233.61, 'avr': 2189.81, 'jan': 2154.11}
AGE = [('100', 1.0, '18 ans et plus (contrat de travail ordinaire)'), ('90', .9, 'Étudiant de 20 ans'),
       ('85', .85, 'Étudiant de 19 ans'), ('79', .79, 'Étudiant de 18 ans'), ('73', .73, 'Étudiant de 17 ans'),
       ('67', .67, 'Étudiant de 16 ans')]
BA, BB = 127.54, 171.99


def e(x, d=2):
    s = f"{x:,.{d}f}".replace(',', ' ').replace('.', ',')
    return s + ' €'


def z(x, d=2):
    return f"{x:,.{d}f}".replace(',', ' ').replace('.', ',')


def smin(h=38, f=38, r=R, pct=1.0):
    full = round(r * pct, 2)
    m = full * h / f
    hr = full * 3 / (13 * f)
    frac = min(1, round(h / f, 2))
    onss = m * .1307
    s_ref = m if h > f else full
    ba = BA if s_ref <= 2937.93 else (BA - .2739 * (s_ref - 2937.93) if s_ref <= 3403.62 else 0)
    bb = BB if s_ref <= 2300.62 else (BB - .2699 * (s_ref - 2300.62) if s_ref <= 2937.93 else 0)
    bonus = frac * (ba + bb)
    left = max(0, onss - bonus)
    return dict(full=full, m=m, hr=hr, y=m * 12, onss=onss, bonus=min(bonus, onss), left=left, after=m - left)


D = smin()
assert round(D['hr'], 4) == 13.5644 and round(D['onss'], 2) == 291.93 and D['left'] == 0

# Tableau des régimes horaires
REG = [(38, 38, 'Temps plein 38 h'), (30.4, 38, '4/5 (30,4 h)'), (28.5, 38, '3/4 (28,5 h)'), (19, 38, 'Mi-temps (19 h)'),
       (40, 40, 'Temps plein 40 h'), (39, 39, 'Temps plein 39 h')]
T_REG = table(['Régime', 'Brut mensuel minimum', 'Brut horaire', 'Brut annuel (12 mois)', 'ONSS après bonus'],
              [[n, e(smin(h, f)['m']), e(smin(h, f)['hr']), e(smin(h, f)['y']), e(smin(h, f)['left'])] for h, f, n in REG])

# Historique
HIST = [('1er avril 2022', 1806.16, 'accord social 2021, 1re hausse'), ('1er avril 2024', 2029.88, 'accord social 2021, 2e hausse'),
        ('1er mai 2024', 2070.48, 'indexation'), ('1er février 2025', 2111.89, 'indexation'),
        ('1er janvier 2026', 2154.11, 'indexation'), ('1er avril 2026', 2189.81, 'CCT n° 43/18 : + 35,70 €'),
        ('1er juillet 2026', 2233.61, 'indexation de 2 %')]
T_HIST = table(['Depuis le', 'RMMMG brut temps plein', 'Pourquoi'], [[d, e(v), w] for d, v, w in HIST])

# Étudiants
T_ETU = table(['Âge (contrat d’étudiant)', 'Pourcentage', 'Brut mensuel temps plein', 'Brut horaire (38 h)'],
              [[n.replace('Étudiant de ', ''), k + ' %', e(smin(r=R, pct=p)['full']), e(smin(r=R, pct=p)['hr'])] for k, p, n in AGE[1:]])

E_MI = smin(19, 38)
E_45 = smin(30.4, 38)
E_40 = smin(40, 40)
E_AV = smin(r=2189.81)
E_JA = smin(r=2154.11)
E_ST = smin(r=R, pct=.85)
J27 = R * 1.02
gain_jul = (R - 2189.81)
gain_jul_y = gain_jul * 6

form = ('<form class="card" id="form" onsubmit="return false"><h2>Vos données</h2>'
        '<label class="f"><span>Vos heures par semaine</span><input id="h" inputmode="decimal" value="38"><small>Mi-temps à 38 h : 19. Quatre cinquièmes : 30,4.</small></label>'
        '<label class="f"><span>Heures d’un temps plein dans l’entreprise</span><input id="f" inputmode="decimal" value="38"><small>Souvent 38 h ; certaines entreprises travaillent 39 ou 40 h avec des jours de repos compensatoire.</small></label>'
        '<label class="f"><span>Âge et type de contrat</span><select id="a">'
        + ''.join(f'<option value="{k}"{" selected" if k == "100" else ""}>{n}{"" if k == "100" else " (" + k + " %)"}</option>' for k, p, n in AGE)
        + '</select><small>Les pourcentages réduits ne valent que pour un contrat d’occupation d’étudiant avant 21 ans.</small></label>'
        '<label class="f"><span>Période</span><select id="p"><option value="jul" selected>Depuis le 1er juillet 2026 (2 233,61 €)</option>'
        '<option value="avr">1er avril – 30 juin 2026 (2 189,81 €)</option><option value="jan">1er janvier – 31 mars 2026 (2 154,11 €)</option></select></label>'
        '</form>')

calc = r'''function calc(){const P={jul:2233.61,avr:2189.81,jan:2154.11},per=$('p')?$('p').value:'jul',a=$('a')?num('a')/100:1,R=Math.round(P[per]*a*100)/100,h=num('h'),f=num('f')||38,m=R*h/f,hr=R*3/(13*f);
 const r=[['Salaire horaire minimum',mf(hr,2)],['Par an (12 mois)',mf(m*12,2)],['Minimum temps plein ('+(a<1?Math.round(a*100)+' %':'100 %')+')',mf(R,2)]];
 let note='';
 if(per==='jul'&&a===1){const fr=Math.min(1,Math.round(h/f*100)/100),S=h>f?m:R,bA=S<=2937.93?127.54:S<=3403.62?127.54-.2739*(S-2937.93):0,bB=S<=2300.62?171.99:S<=2937.93?171.99-.2699*(S-2300.62):0,on=m*.1307,bo=Math.min(on,fr*(bA+bB)),left=on-bo;
  r.push(['ONSS travailleur (13,07 %)','− '+mf(on,2),'neg'],['Bonus à l’emploi (volets A + B)','+ '+mf(bo,2),'pos'],['Après ONSS, avant précompte',mf(m-left,2),'t']);
  note='<p class="note">Employé, barème ONSS du 1er juillet 2026. Le précompte professionnel n’est pas déduit : il dépend de votre situation familiale et figure sur votre fiche de paie.</p>'}
 else if(a<1){note='<p class="note">Contrat d’étudiant : les cotisations sociales suivent un régime à part et ne sont pas calculées ici.</p>'}
 else{note='<p class="note">Montant historique. Le calcul ONSS et bonus à l’emploi n’est fait que pour le barème en vigueur.</p>'}
 return big('Minimum mensuel brut',mf(m,2),String(h).replace('.',',')+' h / '+String(f).replace('.',',')+' h')+kv(r)+note}'''

ART = f'''<h2 id="montant">Quel est le salaire minimum en Belgique en 2026 ?</h2>
<p>Depuis le 1er juillet 2026, le salaire minimum interprofessionnel est de <b>2 233,61 € bruts par mois</b> pour un travailleur de 18 ans et plus occupé à temps plein. C’est le chiffre publié par le SPF Emploi. À 38 heures par semaine, cela fait {e(D['hr'], 4)} de l’heure, soit {e(D['hr'])} en arrondi.</p>
<p>Son nom officiel est un peu long : le <i>revenu minimum mensuel moyen garanti</i>, ou RMMMG. « Garanti » veut dire que votre employeur ne peut pas vous payer moins. « Moyen » veut dire qu’on regarde le total du mois, pas chaque heure séparément. On l’appelle aussi salaire minimum interprofessionnel, parce qu’il vaut pour tous les secteurs à la fois. Les règles sont dans la convention collective de travail (CCT) n° 43, signée au Conseil national du Travail (CNT) par les syndicats et les organisations patronales.</p>
<p>En 2026, le montant a bougé trois fois. En janvier, l’indexation l’a porté à 2 154,11 €. En avril, la CCT n° 43/18 a ajouté 35 € bruts, devenus 35,70 € après indexation : 2 189,81 €. En juillet, l’indice-pivot dépassé en juin a déclenché une nouvelle hausse de 2 %. Un salarié payé au minimum toute l’année 2026 a donc vu son brut changer trois fois sur sa fiche de paie.</p>
{T_HIST}
<p class="note">Montants du Conseil national du Travail (tableaux des montants CCT) et du SPF Emploi pour juillet 2026.</p>

<h2 id="heure">Salaire minimum par heure, mi-temps et autres horaires</h2>
<p>Le RMMMG est un montant mensuel. Pour le passer à l’heure, on ne divise pas par 4 semaines. On compte 13 semaines dans un trimestre de 3 mois : salaire mensuel × 3 ÷ (13 × heures par semaine). Avec 38 heures : 2 233,61 × 3 ÷ 494 = {e(D['hr'], 4)}. Le SPF Emploi utilise exactement ce calcul.</p>
<p>Si votre entreprise travaille 40 heures, le salaire horaire minimum descend à {e(E_40['hr'])}, car le même montant mensuel est réparti sur plus d’heures. En pratique, ces entreprises donnent souvent des jours de repos en plus pour revenir à 38 heures en moyenne.</p>
<p>À temps partiel, le minimum suit vos heures. Un mi-temps sur une base de 38 heures, c’est 19 heures et {e(E_MI['m'])} bruts. Un 4/5 (30,4 heures), c’est {e(E_45['m'])}. Le salaire horaire, lui, ne change pas : un mi-temps n’est pas payé moins cher à l’heure.</p>
<div id="regimes">{T_REG}</div>
<p class="note">Calculé avec ce calculateur, barème du 1er juillet 2026. Dernière colonne : cotisation ONSS du travailleur après le bonus à l’emploi (employé).</p>

<h2 id="net">Salaire minimum net : combien reste-t-il ?</h2>
<p>Sur un salaire brut belge, on retire d’abord la cotisation de sécurité sociale du travailleur, appelée ONSS : 13,07 % du brut. Sur 2 233,61 €, cela fait {e(D['onss'])}. Mais au salaire minimum, cette retenue disparaît presque toujours. La raison s’appelle le <i>bonus à l’emploi</i>.</p>
<p>Le bonus à l’emploi est une réduction des cotisations sociales personnelles pour les bas salaires. Depuis le 1er juillet 2026, pour un employé à temps plein, il comprend deux parts. Le volet A vaut 127,54 € par mois tant que le salaire de référence ne dépasse pas 2 937,93 €. Le volet B vaut 171,99 € tant qu’il ne dépasse pas 2 300,62 €. Ensemble : <b>299,53 €</b>. C’est plus que les {e(D['onss'])} de cotisation. Or le bonus ne peut jamais dépasser la cotisation due. Résultat : l’ONSS retenu sur votre salaire minimum tombe à 0 €.</p>
<p>À temps partiel, le bonus est réduit dans la même proportion que vos heures. Comme la cotisation baisse aussi dans la même proportion, la retenue reste nulle. Par exemple à mi-temps : {e(E_MI['onss'])} de cotisation et autant de bonus.</p>
<p>Après l’ONSS vient le précompte professionnel, c’est-à-dire l’avance sur l’impôt que l’employeur retient chaque mois. Il dépend de votre situation : isolé ou marié, enfants à charge, autres revenus du ménage. Au niveau du salaire minimum, il est faible, mais nous ne l’avons pas calculé ici, faute d’une formule officielle que l’on puisse reproduire ligne par ligne. Votre fiche de paie le montre. Pour une estimation plus complète, utilisez notre <a href="/be/salaire-brut-net.html">calcul salaire brut-net</a>.</p>
<p>Un conseil simple : si vous gagnez à peine plus que le minimum, regardez la ligne « bonus à l’emploi » sur votre fiche de paie. Le volet B diminue dès 2 300,62 € bruts et le volet A s’arrête complètement vers 3 400 €. Une augmentation de 100 € bruts dans cette zone ne donne donc pas 100 € de plus en net.</p>

<h2 id="qui">Qui a droit au salaire minimum ?</h2>
<p>La CCT n° 43 vise tous les travailleurs de 18 ans et plus liés par un contrat de travail dans le secteur privé. Il n’y a plus de condition d’ancienneté : un premier emploi y a droit dès le premier jour.</p>
<p>Le RMMMG est un plancher. Chaque secteur a sa commission paritaire (CP), qui fixe souvent des barèmes plus élevés selon la fonction et l’ancienneté. Votre employeur doit appliquer le montant le plus haut des deux. Le numéro de votre CP figure sur votre contrat ou votre fiche de paie. Beaucoup d’employés dépendent de la CP 200, la commission paritaire auxiliaire pour employés, qui a ses propres barèmes.</p>
<p>Le minimum se vérifie sur le salaire brut du mois. En cas de doute sur votre situation, le Contrôle des lois sociales du SPF Emploi répond aux travailleurs et peut intervenir auprès de l’employeur.</p>

<h2 id="etudiant">Salaire minimum étudiant : les pourcentages par âge</h2>
<p>Les étudiants de moins de 21 ans sous contrat d’occupation d’étudiant ne relèvent pas de la CCT n° 43. Pour eux, s’il n’y a pas de barème sectoriel plus favorable, le minimum est un pourcentage du RMMMG selon l’âge. À 21 ans, l’étudiant a droit aux 100 %.</p>
<div id="etu">{T_ETU}</div>
<p class="note">Tableau du SPF Emploi en vigueur depuis le 1er juillet 2026. Le montant horaire est indicatif.</p>
<p>Exemple : Inès a 19 ans et travaille l’été dans un magasin sous contrat d’étudiant. Sans barème sectoriel plus élevé, elle a droit au moins à {e(E_ST['hr'])} bruts de l’heure. Pour 20 heures par semaine pendant un mois, cela fait 20 × {z(E_ST['hr'])} × 13 ÷ 3 = {e(20 * E_ST['hr'] * 13 / 3)} bruts. Attention : ces pourcentages réduits ne valent pas pour un jeune de 18 ans sous contrat de travail ordinaire, qui a droit au minimum complet.</p>

<h2 id="exemples">Quatre exemples calculés</h2>
<h3>Mi-temps à 19 heures</h3>
<p>Karim travaille 19 heures sur une base de 38. Son minimum : 2 233,61 × 19 ÷ 38 = <b>{e(E_MI['m'])}</b> bruts par mois, {e(E_MI['y'])} sur douze mois. La cotisation ONSS de {e(E_MI['onss'])} est entièrement compensée par le bonus à l’emploi.</p>
<h3>Ce que la hausse de juillet a changé</h3>
<p>Entre juin et juillet 2026, le minimum à temps plein est passé de 2 189,81 € à 2 233,61 €, soit {e(gain_jul)} de plus par mois. Sur les six derniers mois de l’année, cela représente {e(gain_jul_y)} bruts. Si votre fiche de paie de juillet affichait encore l’ancien montant alors que vous êtes au minimum, demandez une régularisation.</p>
<h3>Une entreprise à 40 heures</h3>
<p>Sofia travaille 40 heures par semaine dans une entreprise où c’est le temps plein. Son minimum mensuel reste 2 233,61 €, mais son minimum horaire est de {e(E_40['hr'])} au lieu de {e(D['hr'])}. Si elle ne preste que 32 heures dans cette entreprise, son minimum est 2 233,61 × 32 ÷ 40 = {e(smin(32, 40)['m'])}.</p>
<h3>Au premier trimestre 2026</h3>
<p>Pour vérifier un salaire de janvier à mars 2026, prenez 2 154,11 € : {e(E_JA['hr'])} de l’heure à 38 heures. Pour avril à juin, 2 189,81 € : {e(E_AV['hr'])}. Le calculateur ci-dessus permet de choisir la période.</p>

<h2 id="index">Indexation : quand le salaire minimum augmente-t-il ?</h2>
<p>Le RMMMG est lié à l’indice des prix à la consommation. Quand l’indice santé lissé dépasse l’indice-pivot, le minimum augmente de 2 % le mois suivant. C’est ce qui s’est passé en juin 2026 : l’indice-pivot de 100,28 a été dépassé, et le minimum a augmenté au 1er juillet.</p>
<p>Le Bureau fédéral du Plan prévoyait le 1er décembre 2026 que l’indice-pivot suivant (102,29) serait dépassé en décembre 2026. Si cette prévision se confirme, le RMMMG augmenterait encore de 2 % au 1er janvier 2027, vers environ {e(J27)}. Ce n’est qu’une prévision : le chiffre officiel tombe quand Statbel publie l’indice de décembre.</p>
<p>À côté de l’indexation, le salaire minimum peut aussi augmenter par une décision des partenaires sociaux, comme la hausse de 35 € d’avril 2026. Les barèmes sectoriels, eux, suivent le rythme d’indexation propre à chaque commission paritaire : certains secteurs indexent une fois par an en janvier, d’autres à chaque dépassement de l’indice-pivot.</p>

<h2 id="erreurs">Erreurs fréquentes</h2>
<ul>
<li><b>Diviser par 4 pour avoir le montant hebdomadaire.</b> Un mois compte en moyenne 13 ÷ 3 = 4,33 semaines. 2 233,61 € par mois, c’est environ {e(R * 3 / 13)} par semaine, pas {e(R / 4)}.</li>
<li><b>Confondre minimum interprofessionnel et barème sectoriel.</b> Si votre CP prévoit plus, c’est le montant le plus haut qui compte.</li>
<li><b>Appliquer les pourcentages « étudiant » à un jeune salarié.</b> Ils ne valent que sous contrat d’étudiant, avant 21 ans.</li>
<li><b>Prendre le brut pour du net.</b> Au minimum, l’ONSS est neutralisé par le bonus à l’emploi, mais le précompte professionnel reste à déduire.</li>
</ul>
'''

FAQ = [
    ('Quel est le salaire minimum en Belgique en 2026 ?',
     'Depuis le 1er juillet 2026, le revenu minimum mensuel moyen garanti (RMMMG) est de 2 233,61 € bruts par mois pour un travailleur de 18 ans et plus à temps plein. De janvier à mars 2026 il était de 2 154,11 €, d’avril à juin de 2 189,81 €.'),
    ('Quel est le salaire minimum par heure en Belgique ?',
     f'{e(D["hr"])} bruts de l’heure à 38 heures par semaine (2 233,61 × 3 ÷ 13 ÷ 38). À 40 heures, {e(E_40["hr"])}.'),
    ('Combien fait le salaire minimum en net ?',
     f'La cotisation ONSS de 13,07 % ({e(D["onss"])}) est entièrement compensée par le bonus à l’emploi (299,53 € pour un employé à temps plein). Il reste donc 2 233,61 € avant précompte professionnel. Le précompte dépend de votre situation familiale.'),
    ('Quel est le salaire minimum à mi-temps ?',
     f'À mi-temps sur une base de 38 heures (19 heures), le minimum est de {e(E_MI["m"])} bruts par mois depuis le 1er juillet 2026. Le salaire horaire reste {e(D["hr"])}.'),
    ('Comment s’appelle le salaire minimum en Belgique ?',
     'Le revenu minimum mensuel moyen garanti, abrégé RMMMG. On parle aussi de salaire minimum interprofessionnel. Il est fixé par la CCT n° 43 du Conseil national du Travail.'),
    ('Quel est le salaire minimum d’un étudiant ?',
     'Sous contrat d’étudiant et sans barème sectoriel plus favorable : 90 % du RMMMG à 20 ans (2 010,25 €), 85 % à 19 ans (1 898,57 €), 79 % à 18 ans (1 764,55 €), 73 % à 17 ans et 67 % à 16 ans, montants à temps plein depuis le 1er juillet 2026. À 21 ans : 100 %.'),
    ('Le salaire minimum est-il le même pour un ouvrier ?',
     'Oui, le RMMMG de 2 233,61 € vaut pour les ouvriers comme pour les employés de 18 ans et plus. La différence vient des barèmes sectoriels, souvent horaires pour les ouvriers, et du calcul des cotisations ONSS, fait sur 108 % du brut pour un ouvrier.'),
    ('Quand le salaire minimum va-t-il augmenter ?',
     f'Il augmente de 2 % le mois après chaque dépassement de l’indice-pivot. Le Bureau du Plan prévoyait un dépassement en décembre 2026 : dans ce cas, le minimum passerait à environ {e(J27)} au 1er janvier 2027. À confirmer avec l’indice de décembre.'),
    ('Mon employeur peut-il payer moins que le minimum ?',
     'Non, pas pour un travailleur de 18 ans et plus sous contrat de travail. Si votre secteur prévoit un barème plus élevé, c’est ce barème qui s’applique. En cas de problème, vous pouvez contacter votre syndicat ou le Contrôle des lois sociales du SPF Emploi.'),
    ('Combien fait le salaire minimum par an ?',
     f'{e(D["y"])} bruts sur 12 mois à temps plein au montant de juillet 2026. Le double pécule de vacances et une éventuelle prime de fin d’année prévue par votre secteur s’ajoutent.'),
]

SRC = (f'<p class="note" style="overflow-wrap:anywhere">Sources (vérifiées le {CHK}) : '
       '<a href="https://emploi.belgique.be/fr/themes/international/detachement/conditions-de-travail-respecter-en-cas-de-detachement-en-1" rel="nofollow">SPF Emploi – Rémunération (RMMMG 2 233,61 € depuis le 1er juillet 2026)</a> ; '
       '<a href="https://emploi.belgique.be/fr/themes/contrats-de-travail/contrats-de-travail-particuliers/contrat-doccupation-detudiants?id=41944" rel="nofollow">SPF Emploi – Contrat d’occupation d’étudiants (pourcentages par âge)</a> ; '
       '<a href="https://cnt-nar.be/sites/default/files/press_releases/fr/2026-03-24-F.pdf" rel="nofollow">CNT – Communiqué du 24 mars 2026 (CCT n° 43/18)</a> ; '
       '<a href="https://cnt-nar.be/sites/default/files/documents/fr/CCT%20n%C2%B0%2043%20(Version%20coordonn%C3%A9e)%20-%20mai%202026.pdf" rel="nofollow">CNT – CCT n° 43, version coordonnée</a> ; '
       '<a href="https://cnt-nar.be/fr/documents/montants-des-cct" rel="nofollow">CNT – Montants des CCT</a> ; '
       '<a href="https://www.socialsecurity.be/employer/instructions/dmfa/fr/latest/instructions/deductions/workers_reductions/workbonus.html" rel="nofollow">ONSS – Instructions administratives, bonus à l’emploi</a> ; '
       '<a href="https://www.plan.be/en/data/consumer-price-index-inflation-forecasts" rel="nofollow">Bureau fédéral du Plan – Prévisions d’inflation</a>. '
       'Exemples calculés avec la formule de ce calculateur. À titre indicatif ; la fiche de paie et votre commission paritaire font foi.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Questions fréquentes</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Salaire minimum Belgique 2026 : 2 233,61 € brut, horaire et net'
DESC = 'Salaire minimum belge (RMMMG) depuis le 1er juillet 2026 : 2 233,61 € brut à temps plein, 13,56 €/h à 38 h. Mi-temps, étudiants, net après bonus à l’emploi.'
SUMMARY = ('Le salaire minimum belge (RMMMG) est de 2 233,61 € bruts par mois à temps plein depuis le 1er juillet 2026, '
           'soit 13,56 € de l’heure à 38 heures. Au minimum, la cotisation ONSS de 13,07 % est entièrement compensée par le '
           'bonus à l’emploi ; seul le précompte professionnel reste à déduire.')

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Par', 'Hong Life Calculators'), ('Vérifié le', CHK), ('Sources', 'SPF Emploi, CNT, ONSS, Bureau du Plan')],
            [('form', 'Calculateur'), ('montant', 'Montant 2026'), ('heure', 'Par heure et temps partiel'), ('net', 'Salaire minimum net'),
             ('qui', 'Qui y a droit'), ('etudiant', 'Étudiants'), ('exemples', 'Exemples'), ('index', 'Indexation'),
             ('erreurs', 'Erreurs fréquentes'), ('faq', 'Questions fréquentes')],
            'Sur cette page', views=('#regimes', 'fr'))
    print(out)
    print(D)
