"""France – calcul des heures supplémentaires (majoration 25 % / 50 %), enrichi le 11/12/2026.
Exemples calculés avec la formule du calculateur ci-dessous (réimplémentée en Python : hs()) :
taux horaire = salaire mensuel brut / 151,67 (ou taux saisi) ; h1 = min(h, 43) - 35 heures à +25 % (ou taux d'accord),
h2 = h - 43 heures à +50 % (ou taux d'accord) ; mois = semaine x 52 / 12 ; réduction salariale au plus 11,31 %.
Calculateur corrigé : les 8 premières heures et les suivantes prenaient le même taux dès qu'un accord était saisi (on peut
maintenant saisir deux taux d'accord) ; affichage d'heures du type 8,299999 ; ajout du salaire mensuel (÷ 151,67), du salaire
de la semaine, de l'estimation par mois (× 52/12), du nombre de semaines avant d'atteindre le contingent de 220 h, et
d'alertes : taux d'accord < 10 %, plus de 48 h, plus de 44 h (moyenne sur 12 semaines), taux horaire sous le SMIC (12,51 €).
Sources officielles vérifiées le 11 décembre 2026 :
- code.travail.gouv.fr art. L3121-36 : à défaut d'accord, +25 % pour chacune des 8 premières heures sup au-delà de la durée
  légale hebdomadaire, +50 % pour les suivantes.
- code.travail.gouv.fr art. L3121-33 : taux fixé par accord « ne peut être inférieur à 10 % » ; contrepartie obligatoire en repos
  conventionnelle au moins 50 % des heures au-delà du contingent ; information du CSE.
- code.travail.gouv.fr art. D3121-24 : contingent de 220 heures par salarié à défaut d'accord (pas pour forfait annuel en heures).
- code.travail.gouv.fr art. L3121-38 : à défaut d'accord, COR = 50 % (20 salariés au plus) ou 100 % (plus de 20 salariés).
- code.travail.gouv.fr contribution « Heures supplémentaires » (maj 01/01/2026) : au-delà de 35 h par semaine ; majoration et/ou
  repos compensateur de remplacement ; 220 h à défaut d'accord ; priorité accord d'entreprise > branche > Code.
- economie.gouv.fr « Heures supplémentaires pour les salariés du privé » (écrit le 31/12/2025) : 25 % 36e-43e h, 50 % ensuite ;
  taux conventionnel au moins 10 % ; majoration sur le brut ; COR 50 %/100 % ; repos pris par journée ou demi-journée dès 7 h
  acquises, demande 1 semaine avant, réponse sous 7 jours, report 2 mois max ; indemnité en fin de contrat ; RCR ; déduction
  forfaitaire patronale 1,50 €/h (moins de 20 salariés), 0,50 €/h (au-delà) ; LFSS 2026 étend la déduction aux entreprises
  de 250 salariés et plus au 1er janvier 2026 ; absence (férié, congé) : plus de 35 h payées n'est pas forcément des heures sup.
- service-public.fr F1911 (vérifié 25/09/2025) : 35 h = 151,67 h par mois ; 10 h par jour (12 h dérogations) ; 48 h sur une
  semaine (60 h exceptionnel avec autorisation) ; 44 h en moyenne sur 12 semaines consécutives (46 h par accord) ; pause 20 min
  après 6 h.
- service-public.fr F2300 (vérifié 01/12/2026) + actualité A17008 (26/11/2026) : SMIC 12,51 € brut/h depuis le 1er décembre
  2026 (décret 2026-1082 du 25/11/2026), 1 897,35 € brut/mois pour 35 h, net 1 501,94 € (indicatif) ; avant : 12,31 €.
  Aucune revalorisation au 1er janvier 2027 publiée à ce jour.
- service-public.fr actualité A13182 : réduction de cotisations salariales sur les heures sup, taux maximal 11,31 %, depuis le
  1er janvier 2019 (instruction du 29 mars 2019).
- justice.fr fiche « Impôt sur le revenu : heures supplémentaires imposées ? » (contenu Service-Public/DILA, maj 15/04/2026) :
  exonération dans la limite de 7 500 € par an de rémunération nette imposable (revenus 2025) ; au-delà imposable (exemple
  8 100 - 7 500 = 600 €) ; inclut jours de RTT rachetés et heures complémentaires ; montant prérempli sur la déclaration.
- impots.gouv.fr (node/26331) : « exonérées d'impôt sur le revenu dans la limite de 7 500 € nets » ; cases 1GH / 1HH ; CGI 81 quater.
- senat.fr tableau historique PLFSS 2027 : texte pas encore adopté définitivement au 10/12/2026.
Non repris (non vérifié aujourd'hui) : l'effet des heures sup exonérées sur le revenu fiscal de référence ; la CSG/CRDS sur les
heures sup ; le détail des taux de cotisation composant les 11,31 % ; tout chiffre du PLFSS 2027 (pas voté) ; urssaf.fr
inaccessible depuis notre outil (pages déduction forfaitaire non lues directement) ; L3121-18/20/22 non relus (durées maximales
prises sur service-public F1911).
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/fr/heures-supplementaires.html'
CHK = '11 décembre 2026'
SMIC = 12.51


def hs(t=0.0, h=35.0, a=0.0, a2=0.0, m=0.0):
    t = m / 151.67 if m > 0 else t
    r1 = a / 100 if a > 0 else .25
    r2 = a2 / 100 if a2 > 0 else (a / 100 if a > 0 else .5)
    h = max(0, h)
    h1 = max(0, min(h, 43) - 35); h2 = max(0, h - 43)
    v1 = h1 * t * (1 + r1); v2 = h2 * t * (1 + r2); v = v1 + v2
    return dict(t=t, h1=h1, h2=h2, v1=v1, v2=v2, v=v, week=min(h, 35) * t + v, mois=v * 52 / 12,
                red=v * .1131, hs=h1 + h2, r1=r1, r2=r2)


def e(x, d=2):
    s = f"{x:,.{d}f}".replace(',', ' ').replace('.', ',')
    return s + ' €'


def n(x, d=2):
    return f"{round(x, d):g}".replace('.', ',')


# ---------- exemples ----------
E0 = hs(15, 42)                      # valeurs par défaut du calculateur
assert abs(E0['v'] - 131.25) < 1e-9
E1 = hs(SMIC, 39)                    # SMIC, 39 h
E2 = hs(m=2500, h=42)
E3 = hs(m=3000, h=46)
E4 = hs(m=2000, h=40, a=10)
E5 = hs(20, 48)
E6 = hs(m=2200, h=45, a=15, a2=25)

ex = []
for lab, r, d in [
    ('Au SMIC, contrat de 39 h', E1, f'{n(SMIC)} €/h, 39 h'),
    ('Salaire de 2 500 €', E2, '2 500 €/mois, 42 h'),
    ('Grosse semaine', E3, '3 000 €/mois, 46 h'),
    ('Accord d’entreprise à 10 %', E4, '2 000 €/mois, 40 h, accord 10 %'),
    ('Semaine au maximum légal', E5, '20 €/h, 48 h'),
    ('Accord à 15 % puis 25 %', E6, '2 200 €/mois, 45 h'),
]:
    ex.append([lab, d, f"{n(r['hs'])} h", e(r['v1']), e(r['v2']), '<b>' + e(r['v']) + '</b>', e(r['mois'])])

rates = []
for t in [SMIC, 13, 14, 15, 16, 18, 20, 25]:
    rates.append([e(t), e(t * 1.25), e(t * 1.5), e(8 * t * 1.25)])

sal = []
for m in [1897.35, 2000, 2200, 2500, 2800, 3000, 3500, 4000]:
    t = m / 151.67
    sal.append([e(m, 2 if m % 1 else 0), e(t), e(t * 1.25), e(t * 1.5)])

# contrat de 39 h : 4 h sup par semaine, 17,33 h par mois
H39 = 4 * 52 / 12
M39 = 1897.35 + H39 * SMIC * 1.25
# dépassement du contingent : 250 h dans l'année
COR_SMALL = (250 - 220) * .5; COR_BIG = (250 - 220) * 1.0

form = '''<form class="card" id="form" onsubmit="return false"><h2>Vos données</h2><label class="f"><span>Salaire mensuel brut pour 35 h (€, facultatif)</span><input id="m" inputmode="decimal" value="" placeholder="ex. 2 500"><small>Si vous le remplissez, le taux horaire = salaire ÷ 151,67 h et la case suivante est ignorée.</small></label><label class="f"><span>Taux horaire brut (€)</span><input id="t" inputmode="decimal" value="15"><small>SMIC : 12,51 € brut de l’heure depuis le 1er décembre 2026.</small></label><label class="f"><span>Heures travaillées dans la semaine</span><input id="h" inputmode="decimal" value="42"><small>Heures de travail effectif du lundi au dimanche. Les heures sup commencent après 35 h.</small></label><label class="f"><span>Majoration prévue par accord pour la 36e à la 43e heure (%, vide = 25 % légal)</span><input id="a" inputmode="decimal" value="" placeholder="ex. 10"><small>Un accord d’entreprise ou de branche peut fixer un taux d’au moins 10 %.</small></label><label class="f"><span>Majoration par accord au-delà de 43 h (%, vide = même taux que ci-dessus, ou 50 % sans accord)</span><input id="a2" inputmode="decimal" value="" placeholder="ex. 25"></label></form>'''

calc = '''function calc(){const m=num('m'),t=m>0?m/151.67:num('t'),h=Math.max(0,num('h')),a=num('a'),a2=num('a2'),r1=a>0?a/100:.25,r2=a2>0?a2/100:(a>0?a/100:.5),
 h1=Math.max(0,Math.min(h,43)-35),h2=Math.max(0,h-43),v1=h1*t*(1+r1),v2=h2*t*(1+r2),v=v1+v2,hs=h1+h2,
 hh=x=>x.toLocaleString('fr-FR',{maximumFractionDigits:2})+' h',notes=[];
 if((a>0&&a<10)||(a2>0&&a2<10))notes.push('Un accord ne peut pas fixer une majoration inférieure à 10 %. Vérifiez le taux saisi.');
 if(h>48)notes.push('Plus de 48 h dans une semaine : c’est au-dessus de la durée maximale (sauf autorisation exceptionnelle, 60 h au plus).');
 else if(h>44)notes.push('Au-delà de 44 h, attention à la moyenne : 44 h au plus sur 12 semaines consécutives (46 h si un accord le prévoit).');
 if(t>0&&t<12.51)notes.push('Ce taux horaire est sous le SMIC brut (12,51 € depuis le 1er décembre 2026).');
 const rows=[['Taux horaire de base',eur2(t)+(m>0?' (salaire ÷ 151,67 h)':'')],['Heures de la 36e à la 43e ('+hh(h1)+' à +'+pc(r1,0)+')',eur2(v1)],['Heures au-delà de 43 h ('+hh(h2)+' à +'+pc(r2,0)+')',eur2(v2)],['Salaire brut de la semaine (35 h + heures sup)',eur2(Math.min(h,35)*t+v),'t'],['Par mois si chaque semaine est pareille (× 52 / 12)',eur2(v*52/12)],['Réduction de cotisations salariales (au plus 11,31 %)','jusqu’à '+eur2(v*.1131),'pos'],['Semaines pour atteindre le contingent de 220 h',hs>0?Math.ceil(220/hs-1e-9)+' semaines':'—'],['Impôt sur le revenu','exonéré jusqu’à 7 500 € nets par an']];
 return big('Heures sup de la semaine (brut)',eur2(v),hh(hs)+' supplémentaires')+kv(rows)+notes.map(x=>'<p class="note">'+x+'</p>').join('')}'''

FAQ = [
    ("Comment calculer ses heures supplémentaires ?",
     f"Prenez votre taux horaire brut, multipliez-le par 1,25 pour chacune des heures de la 36e à la 43e, puis par 1,5 pour les heures suivantes. Exemple : 42 heures à 15 € de l’heure font 7 heures sup, soit 7 × 15 × 1,25 = <b>{e(E0['v'])}</b> bruts en plus du salaire de 35 h."),
    ("Comment trouver mon taux horaire à partir de mon salaire mensuel ?",
     "Divisez le salaire mensuel brut par 151,67. Ce nombre correspond à 35 heures × 52 semaines ÷ 12 mois. Avec 2 500 € bruts, le taux horaire est de 16,48 €. Prenez bien le brut, pas le net."),
    ("Combien rapporte une heure sup au SMIC en 2026 ?",
     f"Depuis le 1er décembre 2026, le SMIC est de 12,51 € brut de l’heure. Une heure sup majorée à 25 % vaut donc <b>{e(SMIC * 1.25)}</b> brut, et à 50 % {e(SMIC * 1.5)}. Aucune hausse au 1er janvier 2027 n’est publiée à ce jour."),
    ("À partir de quelle heure passe-t-on à 50 % ?",
     "À partir de la 44e heure de la semaine. Les 8 premières heures sup (de la 36e à la 43e) sont majorées de 25 %, toutes les suivantes de 50 %, sauf si un accord collectif prévoit d’autres taux."),
    ("Mon employeur peut-il payer les heures sup à seulement 10 % ?",
     "Oui, si un accord d’entreprise ou, à défaut, un accord de branche le prévoit. 10 % est le plancher : un accord ne peut pas descendre plus bas. Sans accord, ce sont les 25 % et 50 % de la loi qui s’appliquent."),
    ("Les heures supplémentaires sont-elles imposables ?",
     "Elles sont exonérées d’impôt sur le revenu jusqu’à <b>7 500 € nets par an</b>. Au-delà, le surplus est imposé comme un salaire. Le montant exonéré est normalement prérempli sur votre déclaration (case 1GH pour le déclarant 1, 1HH pour le déclarant 2)."),
    ("Paie-t-on des cotisations sur les heures sup ?",
     "Oui, mais moins. Une réduction de cotisations salariales s’applique, au plus 11,31 % de la rémunération des heures sup. Sur 100 € bruts d’heures sup, vous gagnez donc jusqu’à 11,31 € de net en plus par rapport à une prime du même montant."),
    ("Combien d’heures sup peut-on faire par an ?",
     "Sans accord, le contingent est de 220 heures par salarié et par an. On peut le dépasser, mais chaque heure au-delà donne en plus un repos obligatoire. Les limites de durée restent : 10 h par jour, 48 h sur une semaine, 44 h en moyenne sur 12 semaines."),
    ("Qu’est-ce que la contrepartie obligatoire en repos ?",
     f"Un repos payé qui s’ajoute à la majoration pour chaque heure faite au-delà du contingent. Sans accord : 50 % des heures en plus dans une entreprise de 20 salariés au plus, 100 % au-delà. Avec 250 heures sup dans l’année, 30 heures dépassent : {n(COR_SMALL)} heures de repos dans une petite entreprise, {n(COR_BIG)} dans une plus grande."),
    ("Un jour férié compte-t-il pour les 35 heures ?",
     "Non, en principe. On compte le travail effectif. Si vous avez eu un jour férié chômé ou un jour de congé dans la semaine, vous pouvez être payé plus de 35 heures sans avoir fait d’heures sup. Votre convention collective peut prévoir mieux."),
    ("Peut-on remplacer le paiement par du repos ?",
     "Oui, c’est le repos compensateur de remplacement. Le repos peut remplacer tout ou partie du paiement. Il faut un accord collectif, ou, sans délégué syndical, que le CSE ne s’y oppose pas."),
]

art = f'''
<p>En 2026, sans accord collectif, une heure supplémentaire est payée <b>25 % de plus</b> de la 36e à la 43e heure de la semaine, puis <b>50 % de plus</b> à partir de la 44e. Au SMIC (12,51 € brut depuis le 1er décembre 2026), cela fait {e(SMIC * 1.25)} puis {e(SMIC * 1.5)} de l’heure. Les heures sup sont exonérées d’impôt sur le revenu jusqu’à 7 500 € nets par an.</p>

<h2 id="regles">Les règles en un coup d’œil</h2>
<p>Une heure supplémentaire, c’est une heure de travail faite au-delà de 35 heures dans la semaine, à la demande ou avec l’accord de l’employeur. La semaine se compte en général du lundi 0 h au dimanche 24 h. On ne fait pas la moyenne sur le mois : une semaine à 40 heures suivie d’une semaine à 30 heures donne quand même 5 heures sup.</p>
{table(['Règle', 'Sans accord (loi)', 'Ce qu’un accord peut changer'], [
    ['Seuil de déclenchement', 'Au-delà de 35 h par semaine', 'Rien : 35 h reste la durée légale'],
    ['36e à 43e heure', '+25 %', 'Autre taux, au moins 10 %'],
    ['44e heure et suivantes', '+50 %', 'Autre taux, au moins 10 %'],
    ['Contingent annuel', '220 heures par salarié', 'Un autre volume'],
    ['Repos au-delà du contingent', '50 % (20 salariés au plus) ou 100 % (plus de 20)', 'Au moins 50 %'],
    ['Durée maximale par jour', '10 heures', 'Jusqu’à 12 heures dans certains cas'],
    ['Durée maximale par semaine', '48 heures', '60 heures avec autorisation exceptionnelle'],
    ['Moyenne sur 12 semaines', '44 heures', 'Jusqu’à 46 heures'],
    ['Impôt sur le revenu', 'Exonéré jusqu’à 7 500 € nets par an', '—'],
    ['Cotisations salariales', 'Réduction jusqu’à 11,31 %', '—'],
])}
<p>Dans l’ordre, c’est l’accord d’entreprise qui compte d’abord, puis l’accord de branche (votre convention collective), et seulement ensuite le Code du travail. Un accord peut donc être moins favorable que la loi sur le taux, dans la limite de 10 %. Le nom de votre convention figure sur votre bulletin de paie.</p>

<h2 id="taux">Taux horaire : par où commencer</h2>
<p>Tout part du taux horaire brut. Si vous êtes payé au mois, divisez votre salaire brut par <b>151,67</b>. Ce nombre n’est pas sorti d’un chapeau : 35 heures × 52 semaines ÷ 12 mois = 151,67 heures par mois. Avec 2 500 € bruts, on trouve 16,48 € de l’heure.</p>
{table(['Salaire mensuel brut (35 h)', 'Taux horaire', 'Heure sup à +25 %', 'Heure sup à +50 %'], sal)}
<p>La première ligne est le SMIC mensuel brut en vigueur : 1 897,35 € pour 35 heures. La majoration se calcule sur le brut. Certaines primes liées au travail lui-même peuvent entrer dans la base de calcul, mais pas les remboursements de frais. En cas de doute, demandez au service paie quelle base il utilise.</p>
<h3>Valeur d’une heure sup selon le taux horaire</h3>
{table(['Taux horaire brut', 'À +25 %', 'À +50 %', '8 h à +25 % (une semaine de 43 h)'], rates)}

<h2 id="exemples">Exemples chiffrés</h2>
<p>Les montants sont bruts, par semaine, et sortent de la formule du calculateur. La dernière colonne multiplie par 52 et divise par 12 pour donner une idée par mois, si toutes les semaines se ressemblent.</p>
<div id="ex-table">{table(['Situation', 'Données', 'Heures sup', 'À +25 % (ou accord)', 'Au-delà de 43 h', 'Total semaine', 'Par mois'], ex)}</div>
<p>Le premier cas est très courant : un contrat à 39 heures payé au SMIC. Les 4 heures au-delà de 35 h sont des heures sup « structurelles », payées chaque mois. 4 × 52 ÷ 12 = 17,33 heures par mois. Le salaire brut du mois devient 1 897,35 + 17,33 × 12,51 × 1,25 = <b>{e(M39)}</b>.</p>
<p>Dans la grosse semaine à 46 heures avec 3 000 € par mois, le taux horaire est de {e(E3['t'])}. Les 8 premières heures sup rapportent {e(E3['v1'])}, les 3 suivantes, payées à 50 %, {e(E3['v2'])}. Les trois dernières heures valent chacune {e(E3['t'] * 1.5)}, contre {e(E3['t'] * 1.25)} pour les huit premières.</p>
<p>L’accord à 10 % change beaucoup de choses. À 2 000 € par mois et 40 heures, les 5 heures sup rapportent {e(E4['v'])} au lieu de {e(hs(m=2000, h=40)['v'])} avec le taux légal. Sur un an de semaines pareilles, l’écart dépasse {e(int((hs(m=2000, h=40)['v'] - E4['v']) * 52 // 10 * 10), 0)} bruts. Si on vous annonce des heures sup « à 10 % », demandez quel accord le prévoit.</p>
<p>Dernier cas : certains accords fixent deux paliers, par exemple 15 % puis 25 %. À 2 200 € et 45 heures, 8 heures à 15 % et 2 heures à 25 % donnent {e(E6['v'])} pour la semaine. Saisissez les deux taux dans le calculateur pour reproduire ce calcul.</p>

<h2 id="impot">Impôt et cotisations : ce qu’il reste en net</h2>
<p>Deux avantages se cumulent. D’abord une réduction des cotisations salariales sur la rémunération des heures sup, jusqu’à <b>11,31 %</b>. Le chiffre exact dépend de vos cotisations retraite : c’est pour cela que le calculateur affiche un maximum. Sur les {e(E0['v'])} de l’exemple par défaut, cela peut représenter jusqu’à {e(E0['red'])} de net en plus.</p>
<p>Ensuite, l’exonération d’impôt sur le revenu. Les heures sup ne sont pas imposées dans la limite de 7 500 € par an de rémunération nette imposable. Au-delà, l’excédent est ajouté à vos salaires imposables. Exemple : 8 100 € nets d’heures sup dans l’année, 7 500 € exonérés, 600 € imposés. Ce plafond inclut les jours de RTT rachetés par l’employeur et, à temps partiel, les heures complémentaires.</p>
<p>Concrètement, vous n’avez rien à faire. L’employeur déclare ces sommes et le montant exonéré est prérempli sur la déclaration de revenus. Vérifiez juste la ligne « heures supplémentaires exonérées » au printemps, surtout si vous avez eu plusieurs employeurs dans l’année.</p>
<p>Côté employeur, il existe aussi une déduction forfaitaire de cotisations patronales : 1,50 € par heure sup dans les entreprises de moins de 20 salariés, 0,50 € au-delà. Depuis le 1er janvier 2026, la loi de financement de la Sécurité sociale l’a étendue aux entreprises de 250 salariés et plus. Cela ne change rien sur votre fiche de paie, mais explique pourquoi les heures sup coûtent un peu moins cher à l’entreprise qu’un salaire classique.</p>
<p class="note">Le budget de la Sécurité sociale pour 2027 est encore en discussion au Parlement au {CHK}. Si les réductions sur les heures sup changent au 1er janvier 2027, nous mettrons cette page à jour. Regardez votre bulletin de janvier.</p>

<h2 id="contingent">Le contingent de 220 heures et le repos obligatoire</h2>
<p>Le <i>contingent</i>, c’est le nombre d’heures sup qu’un employeur peut demander dans l’année sans formalité particulière. Sans accord, il est de 220 heures par salarié. Avec 7 heures sup chaque semaine, on l’atteint en 32 semaines. Le calculateur affiche ce nombre pour votre semaine type.</p>
<p>Le contingent n’est pas un mur. Au-delà, l’employeur doit consulter le comité social et économique (CSE), et chaque heure en plus donne droit à une <i>contrepartie obligatoire en repos</i>, en plus de la majoration en argent :</p>
<ul>
<li>entreprise de 20 salariés au plus : 50 % des heures au-delà du contingent ;</li>
<li>entreprise de plus de 20 salariés : 100 %.</li>
</ul>
<p>Avec 250 heures sup sur l’année, 30 heures dépassent le contingent. Dans une PME de 15 personnes, cela fait {n(COR_SMALL)} heures de repos payé ; dans une entreprise de 50 salariés, {n(COR_BIG)} heures. Ce repos se prend par journée ou demi-journée dès que vous avez 7 heures acquises. Vous le demandez au moins une semaine avant, l’employeur répond dans les 7 jours, et il ne peut pas le repousser de plus de deux mois. Si le contrat s’arrête avant, les heures de repos acquises sont payées.</p>

<h2 id="limites">Jusqu’où peut-on aller ? Les durées maximales</h2>
<p>Même payées, les heures sup ont des limites. Un salarié majeur ne peut pas travailler plus de <b>10 heures par jour</b>, ni plus de 48 heures sur une même semaine. Sur 12 semaines d’affilée, la moyenne ne doit pas dépasser 44 heures. Un accord peut porter la journée à 12 heures et la moyenne à 46 heures ; l’inspection du travail peut autoriser jusqu’à 60 heures sur une semaine, de façon exceptionnelle.</p>
<p>Faisons le calcul. Six semaines à 48 heures, puis six semaines à 40 heures : la moyenne est de 44 heures, c’est la limite. Douze semaines à 46 heures sans accord qui le permet : c’est trop, même si chaque semaine reste sous 48 heures. Après 6 heures de travail d’affilée, une pause d’au moins 20 minutes est obligatoire.</p>

<h2 id="repos">Payé ou récupéré : le repos compensateur de remplacement</h2>
<p>Certaines entreprises préfèrent donner du temps plutôt que de l’argent. C’est le <i>repos compensateur de remplacement</i>. Il peut remplacer tout le paiement des heures sup ou une partie seulement. Le détail (durée du repos, délai pour le prendre) est fixé par l’accord : lisez-le avant d’accepter. Il faut un accord collectif ; dans une entreprise sans délégué syndical, l’employeur peut le mettre en place si le CSE ne s’y oppose pas.</p>
<p>Notre avis : si vous avez déjà beaucoup d’heures sup et peu de temps libre, le repos vaut souvent mieux que quelques euros nets. Si vous êtes loin des 7 500 € d’exonération et que vous avez besoin de trésorerie, le paiement reste plus intéressant, car il est défiscalisé.</p>

<h2 id="pieges">Les erreurs fréquentes sur la fiche de paie</h2>
<ul>
<li>Compter les heures sur le mois. Les 35 heures s’apprécient semaine par semaine, sauf aménagement du temps de travail prévu par accord (annualisation, modulation).</li>
<li>Oublier le palier de 50 %. Au-delà de 43 heures, l’heure doit être majorée de 50 %, sauf accord.</li>
<li>Confondre heures sup et heures complémentaires. À temps partiel, les heures au-delà du contrat sont des heures complémentaires, avec d’autres taux.</li>
<li>Croire qu’un jour férié compte comme travaillé. Un férié chômé ou un congé ne compte pas pour le seuil de 35 heures, sauf convention plus favorable.</li>
<li>Ne pas garder de trace. Notez vos horaires réels chaque jour : en cas de litige, ce relevé aide à prouver les heures faites.</li>
</ul>
<p>Cas à part : les salariés qui ont signé une convention de forfait annuel en heures. Le contingent légal de 220 heures ne s’applique pas à eux ; leur convention de forfait fixe le cadre.</p>

<h2 id="faq" style="margin-top:22px">Questions fréquentes</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (vérifiées le {CHK}) : <a href="https://code.travail.gouv.fr/contribution/heures-supplementaires" rel="nofollow">Code du travail numérique – heures supplémentaires</a> ; <a href="https://code.travail.gouv.fr/code-du-travail/l3121-36" rel="nofollow">art. L3121-36</a> ; <a href="https://code.travail.gouv.fr/code-du-travail/l3121-33" rel="nofollow">art. L3121-33</a> ; <a href="https://code.travail.gouv.fr/code-du-travail/l3121-38" rel="nofollow">art. L3121-38</a> ; <a href="https://code.travail.gouv.fr/code-du-travail/d3121-24" rel="nofollow">art. D3121-24</a> ; <a href="https://www.economie.gouv.fr/entreprises/heures-supplementaires-salaries-prive" rel="nofollow">economie.gouv.fr – heures supplémentaires dans le privé</a> ; <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F1911" rel="nofollow">Service-public.fr – durée du travail</a> ; <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F2300" rel="nofollow">Service-public.fr – SMIC</a> ; <a href="https://www.service-public.gouv.fr/particuliers/actualites/A17008" rel="nofollow">SMIC au 1er décembre 2026</a> ; <a href="https://www.service-public.fr/particuliers/actualites/A13182" rel="nofollow">réduction de cotisations salariales</a> ; <a href="https://www.justice.fr/fiche/impot-revenu-heures-supplementaires-imposees" rel="nofollow">heures supplémentaires et impôt sur le revenu</a> ; <a href="https://www.impots.gouv.fr/node/26331" rel="nofollow">impots.gouv.fr – cases 1GH / 1HH</a>. Exemples calculés avec la formule de ce calculateur. Simulation indicative : votre convention collective peut prévoir d’autres taux.</p>'''

out = build(P, 'Heures supplémentaires 2026 : calcul +25 % / +50 %, SMIC 12,51 €, impôt',
            'Calculez vos heures sup : +25 % de la 36e à la 43e heure, +50 % ensuite, taux horaire = salaire ÷ 151,67, exonération d’impôt jusqu’à 7 500 € nets.',
            art, FAQ, form=form, calc=calc)
add_top(out, [('Par', 'Calculatrices Hong Life'), ('Vérifié le', CHK), ('Sources', 'Code du travail, Service-public.fr, economie.gouv.fr')],
        [('form', 'Calculateur'), ('regles', 'Les règles'), ('taux', 'Taux horaire'), ('exemples', 'Exemples chiffrés'),
         ('impot', 'Impôt et cotisations'), ('contingent', 'Contingent de 220 h'), ('limites', 'Durées maximales'),
         ('repos', 'Repos de remplacement'), ('pieges', 'Erreurs fréquentes'), ('faq', 'Questions fréquentes')], 'Sur cette page',
        views=('#ex-table', 'fr'))
print(out)
for k, v in [('E0', E0), ('E1', E1), ('E2', E2), ('E3', E3), ('E4', E4), ('E5', E5), ('E6', E6)]:
    print(k, {a: round(b, 2) for a, b in v.items()})
print('M39', round(M39, 2))
