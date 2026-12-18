"""/be/calcul-heures-supplementaires.html (2026-12-18) — français (Belgique), montants 1 234,56 €.

Formule d'origine : +50 % = heures × taux × 1,5 ; +100 % = heures × taux × 2 ; sursalaire = 0,5 h + 1 h.
Formule correcte (art. 29 loi du 16 mars 1971 : 50 % semaine et samedi, 100 % dimanche et jour férié). Calcul propre à
cette page (grep « pa=a*h*1.5,pb=b*h*2 » dans /tmp/hl_orig : seule cette page ; aucune page /fr/ ne la partage). Pas de patch.
Calculateur étendu (ids h, a, b conservés ; défaut 18 / 5 / 2 → 207,00 € comme avant, Playwright #out identique) :
  - #m salaire mensuel et #w heures/semaine facultatifs : si #m > 0, taux horaire = m × 3 ÷ (13 × w) (remplace #h).
  - #v heures supplémentaires volontaires sans sursalaire (régime « brut = net » depuis le 1/4/2026, 240 h/an,
    exonérées d'ONSS et de précompte) ; avertissement au-delà de 240 h.
  - ONSS travailleur estimé 13,07 % sur les heures majorées ; heures à récupérer (repos compensatoire) = a + b.

Sources officielles consultées le 18/12/2026 :
- SPF Emploi, « Durée du travail et diminution de la durée de travail » : 8 h/jour, 40 h/semaine (38 h depuis 2003) ;
  dérogations 11 h/jour, 50 h/semaine ; limite interne 143 h ; récupération dans la période de référence (trimestre,
  jusqu'à 1 an) ; 65 h récupérables dans les 3 mois qui suivent ; crédit non récupérable 91 h/an, 130 h par procédure
  (AR 11/9/2013), 143 h par CCT sectorielle ; renonciation → 100 % + sursalaire ; sursalaire au-delà de 9 h/jour ou
  40 h/semaine, 50 % (semaine, samedi), 100 % (dimanche, jour férié), payé avec la paie de la période ; CCT peut remplacer
  par repos (½ h par heure à 50 %, 1 h par heure à 100 %) ; volontaires 360 h/an, accord écrit d'un an, reconduction
  tacite, préavis d'un mois, 240 h sans sursalaire ; horeca CP 302 avec caisse enregistreuse 450 h dont 360 sans
  sursalaire ; crédit non récupérable horeca 300 h (360 h avec caisse).
- SPF Emploi, « Conditions de travail – détachement : durée du travail » : 11 h/50 h aussi pour les heures volontaires ;
  sursalaire dû pour 120 des 360 heures (90 des 450 en CP 302) ; pause d'un quart d'heure au-delà de 6 h ;
  repos de 11 h entre deux journées ; interdiction de principe du travail du dimanche.
- SPF Emploi, actualité du 5/5/2026 « Nouvelle réglementation des heures supplémentaires volontaires… – update » :
  1/4/2026 rétroactif ; heures de relance du 1er trimestre 2026 comptées dans les 360 h ; 120 heures de relance
  « brut = net » jusqu'au 31/3/2026 ; temps partiel : 3 ans d'ancienneté à temps partiel et surcroît temporaire ;
  pas pendant un crédit-temps ou congé thématique à temps partiel.
- ONSS, instructions administratives 2026/4 « Heures supplémentaires volontaires » : loi du 18 mai 2026 et AR du
  9 juillet 2026 ; 240 des 360 h sans sursalaire, exonérées de cotisations sociales et de précompte professionnel ;
  si un sursalaire est payé quand même : exonération ONSS, pas de précompte ; heures du 1/1 au 31/3/2026 déduites ;
  48 h/semaine en moyenne sur 4 mois → jamais plus de 174 heures supplémentaires par trimestre.
- SPF Emploi, « Travail à temps partiel – heures complémentaires et sursalaire » : sursalaire 50 %/100 % au-delà d'un
  crédit de 12 h par mois (horaire fixe) ou 3 h 14 min par semaine (horaire variable, max. 168 h).
- Chambre, DOC 56 1243/009 (texte adopté en 2e lecture, identique au texte adopté en plénière DOC 56 1243/011 du
  9/7/2026, loi du 10 juillet 2026 réformant l'IPP) art. 47-48 : art. 154bis et 275/1 CIR 92, « 130 heures » remplacé
  par « 180 heures », 280 h pour travaux routiers/ferroviaires ; art. 49 : effets au 1er janvier 2026.
- Chambre, DOC 56 1324/004 (rapport du 3/4/2026) : horeca 450 h dont 360 sans sursalaire et brut = net.
- ONSS (vérifié 17/12/2026, be_pecule_vacances.py) : cotisation personnelle 13,07 %.
Laissés de côté (texte officiel non lisible aujourd'hui) : pourcentages de la réduction d'impôt (art. 154bis) et de la
dispense de versement du précompte (art. 275/1) pour les heures avec sursalaire ; taux du précompte sur les heures
supplémentaires ; règles propres à chaque commission paritaire (CP 200, construction, etc.) ; flexi-jobs.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/be/calcul-heures-supplementaires.html'
CHK = '18 décembre 2026'


def e(x, d=2):
    s = f"{x:,.{d}f}".replace(',', ' ').replace('.', ',')
    return s + ' €'


def z(x, d=2):
    return f"{x:,.{d}f}".replace(',', ' ').replace('.', ',')


def hrate(m, w=38):
    return m * 3 / (13 * w)


def hs(h=18, a=5, b=2, v=0):
    pa, pb, pv = a * h * 1.5, b * h * 2, v * h
    return dict(h=h, pa=pa, pb=pb, pv=pv, t=pa + pb + pv, sur=a * h * .5 + b * h, onss=(pa + pb) * .1307, rec=a + b)


D = hs()
assert round(D['t'], 2) == 207.00

SAL = [2233.61, 2500, 3000, 3500, 4000, 5000]
T_SAL = table(['Salaire mensuel brut (38 h)', 'Taux horaire', '1 heure à +50 %', '1 heure à +100 %', '10 heures à +50 %', '1 heure volontaire (brut = net)'],
              [[e(m), e(hrate(m)), e(hrate(m) * 1.5), e(hrate(m) * 2), e(hrate(m) * 15), e(hrate(m))] for m in SAL])

H1 = hrate(3000)
E1 = hs(H1, 6, 0)
H2 = hrate(2600)
E2 = hs(H2, 0, 8)
H3 = hrate(3200)
E3 = hs(H3, 0, 0, 20)
H4 = hrate(2233.61)
E4 = hs(H4, 10, 0)
H5 = hrate(2400, 38)  # temps partiel : taux horaire d'un équivalent temps plein 2 400 €
CNT = table(['Situation', 'Sursalaire', 'Récupération', 'ONSS et impôt'], [
    ['Heures supplémentaires classiques (surcroît de travail, inventaire, travaux urgents…)', '50 % (semaine, samedi) ; 100 % (dimanche, jour férié)', 'Oui, heure pour heure, en principe dans le trimestre', 'Normaux ; avantage fiscal pour les 180 premières heures par an'],
    ['Heures classiques que vous choisissez de ne pas récupérer (max. 91 h/an, 130 ou 143 selon le secteur)', '50 % ou 100 %', 'Non : vous êtes payé 100 % + sursalaire', 'Normaux ; avantage fiscal'],
    ['Heures supplémentaires volontaires : les 240 premières heures', 'Pas obligatoire', 'Non', 'Brut = net : pas d’ONSS, pas de précompte'],
    ['Heures volontaires : les 120 suivantes (jusqu’à 360)', '50 % ou 100 %', 'Non', 'Normaux'],
    ['Horeca (CP 302, caisse enregistreuse)', 'Pas obligatoire sur 360 h', 'Non', 'Brut = net sur 360 h, plafond 450 h'],
    ['Temps partiel : heures complémentaires', '50 % ou 100 % après un crédit de 12 h par mois', 'Selon le cas', 'Normaux']])

form = ('<form class="card" id="form" onsubmit="return false"><h2>Vos données</h2>'
        '<label class="f"><span>Salaire horaire brut (€)</span><input id="h" inputmode="decimal" value="18"><small>Ou remplissez le salaire mensuel ci-dessous : le taux horaire sera calculé.</small></label>'
        '<label class="f"><span>Salaire mensuel brut (€, facultatif)</span><input id="m" inputmode="decimal" value="" placeholder="ex. 3 000"><small>Taux horaire = mensuel × 3 ÷ (13 × heures par semaine).</small></label>'
        '<label class="f"><span>Heures par semaine (temps plein)</span><input id="w" inputmode="decimal" value="38"></label>'
        '<label class="f"><span>Heures en semaine / samedi (+50 %)</span><input id="a" inputmode="decimal" value="5"></label>'
        '<label class="f"><span>Heures le dimanche / jour férié (+100 %)</span><input id="b" inputmode="decimal" value="2"></label>'
        '<label class="f"><span>Heures supplémentaires volontaires sans sursalaire (brut = net)</span><input id="v" inputmode="decimal" value="0"><small>Régime depuis le 1er avril 2026 : 240 heures par an sans ONSS ni précompte, sur accord écrit.</small></label>'
        '</form>')

calc = r'''function calc(){const m=num('m'),w=num('w')||38,h=m>0?m*3/(13*w):num('h'),a=num('a'),b=num('b'),v=num('v'),pa=a*h*1.5,pb=b*h*2,pv=v*h,t=pa+pb+pv,on=(pa+pb)*.1307;
 const r=[['Taux horaire utilisé'+(m>0?' (calculé sur le mensuel)':''),mf(h,2)],['Heures à +50 %',mf(pa,2)],['Heures à +100 %',mf(pb,2)],['Dont sursalaire',mf(a*h*.5+b*h,2)]];
 if(v>0)r.push(['Heures volontaires sans sursalaire (brut = net)',mf(pv,2),'pos']);
 r.push(['ONSS travailleur estimé (13,07 % des heures majorées)','− '+mf(on,2),'neg'],['Après ONSS, avant précompte',mf(t-on,2),'t'],['Repos compensatoire à prendre',String(a+b).replace('.',',')+' h']);
 let n='<p class="note">Employé. Le précompte professionnel sur les heures majorées n’est pas déduit ; les 180 premières heures avec sursalaire par an donnent droit à un avantage fiscal. Si vous renoncez à la récupération, ces heures restent payées comme ci-dessus.</p>';
 if(v>240)n+='<p class="note">Au-delà de 240 heures volontaires par an, un sursalaire est dû et l’exonération ne s’applique plus (360 heures au total, 450 dans l’horeca).</p>';
 return big('Rémunération brute',mf(t,2),String(a+b+v).replace('.',',')+(a+b+v>1?' heures':' heure'))+kv(r)+n}'''

ART = f'''<h2 id="combien">Comment sont payées les heures supplémentaires en Belgique ?</h2>
<p>Une heure supplémentaire est payée au salaire horaire normal plus un supplément, le <i>sursalaire</i>. Il est de <b>50 %</b> pour les heures faites en semaine ou le samedi, et de <b>100 %</b> pour le dimanche ou un jour férié. Avec 18 € de l’heure, une heure en semaine rapporte 27 € bruts, une heure le dimanche 36 €.</p>
<p>La règle vient de la loi du 16 mars 1971 sur le travail. Le sursalaire est dû dès que vous dépassez 9 heures sur une journée ou 40 heures sur une semaine, ou une limite plus basse prévue par la convention collective de votre secteur. Il est payé avec le salaire de la période où les heures ont été faites, pas plus tard. Même des heures faites en dehors des règles donnent droit au sursalaire.</p>
<p>Le sursalaire ne remplace pas le repos. En principe, chaque heure supplémentaire se récupère : vous travaillerez moins plus tard, pour revenir à votre durée normale en moyenne. C’est ce qu’on appelle le <i>repos compensatoire</i>. Pendant ce repos, vous recevez votre salaire normal. Au total, une heure faite un mardi vous rapporte donc 50 % en plus tout de suite, puis une heure de congé payé plus tard.</p>
<p>Depuis le 1er avril 2026, il existe aussi des heures supplémentaires volontaires : jusqu’à 360 par an, sans récupération, dont 240 sans sursalaire mais aussi sans cotisations ni impôt. Elles sont expliquées plus bas.</p>

<h2 id="calcul">Comment calculer ses heures supplémentaires</h2>
<p>Il faut d’abord votre salaire horaire. Si vous êtes payé au mois, la formule belge est : salaire mensuel × 3 ÷ (13 × heures par semaine). On prend 3 mois et 13 semaines, parce qu’un trimestre compte 13 semaines. Avec 3 000 € bruts et 38 heures : 3 000 × 3 ÷ 494 = <b>{e(H1)}</b> de l’heure.</p>
<p>Ensuite : heures à 50 % × taux × 1,5, plus heures à 100 % × taux × 2. Le calculateur fait les deux, et peut partir de votre salaire mensuel si vous le remplissez.</p>
<div id="taux">{T_SAL}</div>
<p class="note">Calculé avec la formule de ce calculateur, base 38 heures par semaine. 2 233,61 € est le salaire minimum interprofessionnel depuis le 1er juillet 2026.</p>
<p>Le sursalaire se calcule sur la rémunération normale, celle que vous auriez touchée pour une heure ordinaire. Si le taux horaire sur votre fiche de paie ne correspond pas au résultat de la formule, demandez à votre secrétariat social comment il a été calculé : certains secteurs ont leurs propres règles.</p>

<h2 id="types">Heures classiques, volontaires, complémentaires : quelle différence ?</h2>
<p>En Belgique, trois mots désignent des choses différentes, et la paie change selon le cas.</p>
<div id="regimes">{CNT}</div>
<p class="note">Sources : SPF Emploi, ONSS, Chambre (loi du 10 juillet 2026 sur l’impôt des personnes physiques). Règles générales ; votre commission paritaire peut prévoir mieux.</p>

<h2 id="volontaires">Heures supplémentaires volontaires 2026 : 360 heures, dont 240 « brut = net »</h2>
<p>Depuis le 1er avril 2026 (loi du 18 mai 2026, avec effet rétroactif), chaque travailleur peut faire jusqu’à <b>360 heures supplémentaires volontaires</b> par année civile, dans tous les secteurs. Il ne faut pas de motif particulier, et ces heures ne se récupèrent pas. Elles ne comptent pas non plus dans la limite interne dont on parle plus bas.</p>
<p>Pour 240 de ces 360 heures, l’employeur ne doit pas de sursalaire. En échange, elles sont <b>exonérées de cotisations ONSS et de précompte professionnel</b>. C’est ce que tout le monde appelle « brut = net ». Si l’employeur paie quand même un sursalaire sur ces heures, l’exonération de l’ONSS reste, mais le précompte est alors retenu. Les 120 autres heures donnent droit au sursalaire normal de 50 ou 100 %.</p>
<p>Dans l’horeca (commission paritaire 302), le plafond est de 450 heures, dont 360 sans sursalaire et brut = net, si l’établissement utilise une caisse enregistreuse.</p>
<h3>Les conditions</h3>
<p>Il faut un accord écrit entre vous et votre employeur. Depuis la réforme, il vaut un an au lieu de six mois et se renouvelle tout seul, sauf si l’un des deux y met fin avec un préavis d’un mois. Un accord de six mois signé avant le 1er avril 2026 reste valable jusqu’à son terme ; il faut ensuite en signer un nouveau.</p>
<p>Les limites de durée restent : pas plus de 11 heures par jour ni 50 heures par semaine. Et la règle européenne de 48 heures par semaine en moyenne sur quatre mois fixe un plafond absolu : jamais plus de 174 heures supplémentaires par trimestre.</p>
<p>À temps partiel, c’est plus strict. Depuis le 1er avril 2026, il faut travailler à temps partiel depuis au moins trois ans et que l’entreprise connaisse un surcroît temporaire de travail. Les personnes en crédit-temps ou en congé parental à temps partiel ne peuvent pas faire d’heures volontaires.</p>
<h3>Et les heures de relance ?</h3>
<p>Les « heures de relance » étaient l’ancien système : 120 heures par an, brut = net. Il a pris fin le 31 mars 2026. Les heures volontaires et de relance faites entre le 1er janvier et le 31 mars 2026 sont déduites du nouveau total de 360 heures pour 2026. Si vous en avez fait 50 au premier trimestre, il vous en reste 310 pour le reste de l’année.</p>
<p>Notre avis : pour quelques heures par mois, les heures volontaires brut = net sont souvent plus intéressantes en poche que des heures classiques à 50 %, surtout avec un salaire moyen ou élevé, parce que le sursalaire classique passe ensuite par l’ONSS et le précompte. Mais elles ne donnent aucun repos en échange. Si vous êtes déjà fatigué, une heure récupérée vaut parfois plus qu’une heure payée.</p>

<h2 id="exemples">Cinq exemples calculés</h2>
<h3>Six heures le samedi pour un employé à 3 000 €</h3>
<p>Taux horaire : {e(H1)}. Six heures à +50 % : 6 × {z(H1)} × 1,5 = <b>{e(E1['pa'])}</b> bruts, dont {e(E1['sur'])} de sursalaire. L’ONSS de 13,07 % retire environ {e(E1['onss'])}. Il récupérera aussi 6 heures de repos payé plus tard dans le trimestre.</p>
<h3>Une journée de 8 heures un dimanche</h3>
<p>Salaire de 2 600 € à 38 heures, soit {e(H2)} de l’heure. Huit heures à +100 % : 8 × {z(H2)} × 2 = <b>{e(E2['pb'])}</b> bruts. Le travail du dimanche est en principe interdit en Belgique ; il n’est permis que dans certains secteurs et situations, mais quand il a lieu, c’est le taux de 100 %.</p>
<h3>Vingt heures volontaires brut = net</h3>
<p>Salaire de 3 200 € à 38 heures : {e(H3)} de l’heure. Vingt heures volontaires sans sursalaire : 20 × {z(H3)} = <b>{e(E3['pv'])}</b>, sans ONSS ni précompte. À titre de comparaison, les mêmes 20 heures en heures classiques à +50 % feraient {e(20 * H3 * 1.5)} bruts, dont environ {e(20 * H3 * 1.5 * .1307)} d’ONSS, puis le précompte, avec en plus 20 heures à récupérer.</p>
<h3>Dix heures au salaire minimum</h3>
<p>Au salaire minimum de 2 233,61 €, le taux horaire est {e(H4)} à 38 heures. Dix heures à +50 % rapportent {e(E4['pa'])} bruts. Faites en heures volontaires brut = net, elles rapporteraient {e(10 * H4)} sans retenue.</p>
<h3>Un mi-temps qui fait des heures en plus</h3>
<p>Léa a un contrat de 19 heures par semaine dans un régime fixe. Un mois, elle preste 16 heures de plus que prévu, sans dépasser le temps plein de l’entreprise. Ce sont des <i>heures complémentaires</i>, pas des heures supplémentaires. Les 12 premières heures du mois sont payées au taux normal ; les 4 suivantes avec 50 % de sursalaire. Avec un taux horaire de {e(H5)} (salaire temps plein de 2 400 € à 38 heures), cela fait 12 × {z(H5)} + 4 × {z(H5)} × 1,5 = {e(12 * H5 + 4 * H5 * 1.5)} bruts.</p>

<h2 id="maximum">Combien d’heures supplémentaires maximum ?</h2>
<p>Plusieurs plafonds se superposent. Le plus simple d’abord : une journée de travail ne peut pas dépasser 11 heures, une semaine 50 heures, heures supplémentaires comprises, dans la plupart des cas où des heures supplémentaires sont permises.</p>
<p>Vient ensuite la <i>limite interne</i>. C’est le nombre d’heures que vous pouvez avoir « en avance » sur votre horaire normal pendant la période de référence : 143 heures. Exemple du SPF Emploi : à 40 heures par semaine, à la fin de la sixième semaine, vous ne pouvez pas avoir travaillé plus de 6 × 40 + 143 = 383 heures. Une CCT sectorielle peut relever cette limite. Les heures volontaires n’y entrent pas.</p>
<p>La période de référence est en principe le trimestre. Elle peut être portée à un an par arrêté royal, CCT ou modification du règlement de travail. Le repos compensatoire doit être pris avant la fin de cette période ; 65 heures au plus peuvent encore être récupérées dans les trois mois qui suivent.</p>
''' + table(['Plafond', 'Valeur', 'Remarque'], [
    ['Par jour', '11 heures', 'dans la plupart des dérogations'],
    ['Par semaine', '50 heures', 'aussi pour les heures volontaires'],
    ['Limite interne', '143 heures', 'au-dessus de l’horaire normal, sur la période de référence'],
    ['Heures non récupérées', '91 heures par an', 'jusqu’à 130 par procédure, 143 par CCT ; horeca 300 (360 avec caisse)'],
    ['Heures volontaires', '360 par an', '450 dans l’horeca'],
    ['Plafond européen', '174 heures par trimestre', '48 heures par semaine en moyenne sur 4 mois'],
    ['Pause', '15 minutes', 'dès plus de 6 heures de travail, sauf CCT']]) + f'''

<h2 id="recuperer">Récupérer ou se faire payer ?</h2>
<p>Pour les heures classiques, la récupération est la règle. Mais vous pouvez choisir de ne pas récupérer une partie des heures : 91 heures par année civile, quand elles sont faites pour un surcroît extraordinaire de travail ou une nécessité imprévue. Ce quota peut monter à 130 heures par une procédure prévue par arrêté royal, et à 143 heures seulement par CCT sectorielle.</p>
<p>Ce choix se fait entre le moment où vous prestez les heures et la fin de la période de paie. Si vous renoncez, vous recevez le salaire normal à 100 % plus le sursalaire. Si vous ne renoncez pas, vous recevez seulement le sursalaire tout de suite, et le salaire normal vous est payé pendant les jours de repos. Au bout du compte, l’argent est le même ; ce qui change, c’est le temps libre.</p>
<p>Une CCT peut aussi remplacer le sursalaire par du repos en plus : au moins une demi-heure par heure à 50 %, au moins une heure par heure à 100 %.</p>

<h2 id="impots">Comment sont taxées les heures supplémentaires en Belgique ?</h2>
<p>Les heures avec sursalaire sont soumises à l’ONSS (13,07 % pour le travailleur) et au précompte professionnel, comme le reste du salaire. Mais il existe un avantage fiscal pour les heures qui donnent droit au sursalaire : une réduction d’impôt pour le travailleur et une dispense de précompte pour l’employeur. La loi du 10 juillet 2026 qui réforme l’impôt des personnes physiques a porté ce quota de 130 à <b>180 heures par an</b> dans tous les secteurs, avec effet au 1er janvier 2026. Il est de 280 heures pour certaines entreprises de travaux routiers ou ferroviaires.</p>
<p>Pour le travailleur, la réduction d’impôt apparaît au moment de la déclaration, à partir des heures que l’employeur renseigne sur la fiche fiscale. Si vous avez fait des heures avec sursalaire, vérifiez qu’elles y figurent.</p>
<p>Les 240 heures volontaires sans sursalaire suivent une autre logique : pas de cotisation, pas de précompte, et elles ne sont pas imposées. C’est le cas le plus simple : ce qui est écrit en brut est ce que vous touchez.</p>
'''

FAQ = [
    ('Comment sont payées les heures supplémentaires en Belgique ?',
     'Au salaire horaire normal plus un sursalaire de 50 % en semaine et le samedi, et de 100 % le dimanche et les jours fériés. Le sursalaire est dû au-delà de 9 heures par jour ou 40 heures par semaine, ou d’une limite plus basse prévue par votre secteur.'),
    ('Combien rapportent 5 heures à +50 % et 2 heures à +100 % avec 18 €/h ?',
     '5 × 27 € = 135 € et 2 × 36 € = 72 €, soit 207 € bruts, dont 81 € de sursalaire. L’ONSS de 13,07 % retire environ 27,05 €.'),
    ('Que sont les heures supplémentaires volontaires en 2026 ?',
     'Depuis le 1er avril 2026, jusqu’à 360 heures par an sur accord écrit, sans motif et sans récupération. 240 d’entre elles sont sans sursalaire et brut = net : pas d’ONSS, pas de précompte. Dans l’horeca : 450 heures, dont 360 brut = net.'),
    ('Les heures de relance existent-elles encore ?',
     'Non. Les 120 heures de relance brut = net ont pris fin le 31 mars 2026. Les heures de relance et volontaires faites du 1er janvier au 31 mars 2026 sont déduites du quota de 360 heures de 2026.'),
    ('Combien d’heures supplémentaires maximum par semaine ?',
     'En général, au plus 11 heures par jour et 50 heures par semaine, heures supplémentaires comprises. Sur quatre mois, la moyenne ne peut dépasser 48 heures par semaine, soit au plus 174 heures supplémentaires par trimestre.'),
    ('Combien d’heures supplémentaires par an ?',
     'Pour les heures classiques, la limite interne est de 143 heures au-dessus de l’horaire normal sur la période de référence. Les heures volontaires s’y ajoutent : 360 par an (450 dans l’horeca).'),
    ('Combien d’heures supplémentaires sont défiscalisées en 2026 ?',
     'Les 240 heures volontaires sans sursalaire sont exonérées de précompte et d’ONSS (360 dans l’horeca). Pour les heures avec sursalaire, un avantage fiscal s’applique aux 180 premières heures par an depuis le 1er janvier 2026 (280 pour certains travaux routiers ou ferroviaires).'),
    ('Comment calculer son salaire horaire pour les heures supplémentaires ?',
     f'Salaire mensuel × 3 ÷ (13 × heures par semaine). Avec 3 000 € et 38 heures : {e(H1)} de l’heure. Une heure à +50 % vaut alors {e(H1 * 1.5)}.'),
    ('Un temps partiel peut-il faire des heures supplémentaires ?',
     'Les heures au-delà de votre contrat mais sous le temps plein sont des heures complémentaires : sursalaire de 50 % au-delà d’un crédit de 12 heures par mois en horaire fixe. Pour les heures volontaires, il faut depuis le 1er avril 2026 trois ans à temps partiel et un surcroît temporaire de travail.'),
    ('Doit-on récupérer ses heures supplémentaires ?',
     'Oui pour les heures classiques, en principe avant la fin du trimestre de référence. Vous pouvez renoncer à récupérer jusqu’à 91 heures par an (130 ou 143 selon le secteur) et être payé 100 % + sursalaire. Les heures volontaires ne se récupèrent pas.'),
]

SRC = (f'<p class="note" style="overflow-wrap:anywhere">Sources (vérifiées le {CHK}) : '
       '<a href="https://emploi.belgique.be/fr/themes/reglementation-du-travail/duree-du-travail-et-temps-de-repos/duree-du-travail-et-diminution" rel="nofollow">SPF Emploi – Durée du travail (sursalaire, limite interne, récupération, heures volontaires)</a> ; '
       '<a href="https://emploi.belgique.be/fr/themes/international/detachement/conditions-de-travail-respecter-en-cas-de-detachement-en-0" rel="nofollow">SPF Emploi – Durée du travail et temps de repos</a> ; '
       '<a href="https://emploi.belgique.be/fr/actualites/nouvelle-reglementation-des-heures-supplementaires-volontaires-partir-du-1er-avril-0" rel="nofollow">SPF Emploi – Heures supplémentaires volontaires à partir du 1er avril 2026</a> ; '
       '<a href="https://emploi.belgique.be/fr/themes/reglementation-du-travail/travail-temps-partiel/travail-temps-partiel-heures-complementaires" rel="nofollow">SPF Emploi – Heures complémentaires</a> ; '
       '<a href="https://www.socialsecurity.be/employer/instructions/dmfa/fr/latest/instructions/salary/salary_exclusions/voluntary_overtime.html" rel="nofollow">ONSS – Instructions administratives, heures supplémentaires volontaires</a> ; '
       '<a href="https://www.dekamer.be/FLWB/PDF/56/1243/56K1243009.pdf" rel="nofollow">Chambre – Réforme de l’IPP, art. 47-49 (180 heures)</a> ; '
       '<a href="https://www.lachambre.be/FLWB/PDF/56/1324/56K1324004.pdf" rel="nofollow">Chambre – Rapport DOC 56 1324/004 (horeca)</a>. '
       'Exemples calculés avec la formule de ce calculateur. À titre indicatif ; votre CCT sectorielle et votre fiche de paie font foi.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Questions fréquentes</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Calcul heures supplémentaires Belgique 2026 : +50 %, +100 %, brut = net'
DESC = 'Heures supplémentaires en Belgique : sursalaire 50 % (semaine, samedi) et 100 % (dimanche, férié). 2026 : 360 heures volontaires dont 240 brut = net.'
SUMMARY = ('En Belgique, une heure supplémentaire est payée avec un sursalaire de 50 % en semaine et le samedi, et de 100 % '
           'le dimanche et les jours fériés (18 €/h → 27 € ou 36 €). Depuis le 1er avril 2026, chacun peut aussi faire '
           '360 heures volontaires par an, dont 240 sans sursalaire mais brut = net, sans ONSS ni précompte.')

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('Par', 'Hong Life Calculators'), ('Vérifié le', CHK), ('Sources', 'SPF Emploi, ONSS, Chambre')],
            [('form', 'Calculateur'), ('combien', 'Sursalaire 50 % / 100 %'), ('calcul', 'Comment calculer'), ('types', 'Classiques, volontaires, complémentaires'),
             ('volontaires', 'Heures volontaires 2026'), ('exemples', 'Exemples'), ('maximum', 'Maximum d’heures'),
             ('recuperer', 'Récupérer ou être payé'), ('impots', 'Impôts'), ('faq', 'Questions fréquentes')],
            'Sur cette page', views=('#taux', 'fr'))
    print(out)
    for k, v in [('D', D), ('E1', E1), ('E2', E2), ('E3', E3), ('E4', E4)]:
        print(k, {a: round(b, 2) for a, b in v.items()})
    print('H5', H5)
