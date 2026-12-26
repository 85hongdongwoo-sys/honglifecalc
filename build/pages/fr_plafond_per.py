"""France – plafond de déduction PER et économie d'impôt, enrichi le 11/12/2026.
Exemples calculés avec la formule du calculateur ci-dessous (réimplémentée en Python : per()).
Calculateur corrigé : le champ « revenus nets » appliquait toujours 10 % d'abattement sans plancher ni plafond
(abattement forfaitaire 2025 : 509 € minimum, 14 555 € maximum) et sans option frais réels / bénéfice TNS ;
ajout des cotisations retraite d'entreprise qui réduisent le plafond (PERO, article 83, abondement), du plafond
non utilisé du conjoint (mutualisation, case 6QR) et de la règle des 70 ans (plus de déduction depuis le 1er janvier 2026).
Les ids d'origine (r, v, rep, tmi) sont conservés.
Sources officielles vérifiées le 11 décembre 2026 :
- Légifrance, CGI art. 163 quatervicies (version en vigueur depuis le 21/02/2026, loi n° 2026-103 du 19/02/2026 art. 10) :
  10 % des revenus d'activité professionnelle retenus dans la limite de 8 PASS, ou 10 % du PASS si plus élevé ; plafond
  diminué des cotisations d'entreprise ; reliquat utilisable « au cours de l'une des cinq années suivantes » ; couples
  soumis à imposition commune : limite = total des montants de chaque membre.
- BOFiP BOI-IR-BASE-20-50-30 (version du 10/08/2026) § 40, 50, 60, 80 : report porté de 3 à 5 ans à compter de
  l'imposition des revenus 2026 ; 2026 = plafond 2026 + reliquats 2023, 2024, 2025 ; 2027 = 2024-2026 ; 2028 = 2025-2027 ;
  2029 = 2026-2028 ; 2030 = 2026-2029 ; 2031 = 2026-2030 ; imputation sur le plafond de l'année puis sur le plus ancien ;
  mutualisation sur option du couple.
- BOFiP BOI-IR-BASE-20-50-20 (version du 17/02/2026) : revenus = salaires après cotisations et frais professionnels,
  bénéfices BIC/BNC/BA de N-1 ; PASS de l'année précédant le versement (N-1) ; plancher 10 % du PASS ; plafond 8 PASS ;
  diminution par les cotisations article 83 / PERO / PERECO et l'abondement exonéré.
- BOFiP ACTU-2026-00106 (10/08/2026) : art. 9 LF 2026 (plus de déduction des versements à partir de 70 ans, à compter du
  1er janvier 2026) ; art. 10 (report 5 ans à compter de l'imposition des revenus 2026).
- Service-public.fr A18841 (29/04/2026) : règles PER 2026 ; prélèvements sociaux 17,2 % -> 18,6 % sur les sorties depuis le
  1er janvier 2026 ; pas de déduction à partir de 70 ans ; report de 3 à 5 ans ; mutualisation entre conjoints maintenue.
- entreprendre.service-public.gouv.fr A17990 : PASS 2025 = 47 100 € (PMSS 3 925 €) ; PASS 2024 = 46 368 €.
- entreprendre.service-public.gouv.fr A15386 (maj 02/12/2026) : PASS 2026 = 48 060 € (PMSS 4 005 €) ; PASS 2027 = 48 900 €
  (PMSS 4 075 €), arrêté du 18/11/2026, JO du 28/11/2026.
- impots.gouv.fr brochure IR 2026, aide-mémoire : déduction forfaitaire 10 % sur salaires 2025 : min 509 €, max 14 555 € ;
  épargne retraite versements 2025 : 4 637 € / 37 094 €.
- impots.gouv.fr notice 2041-GX 2026 : max = 10 % de 8 PASS N-1 (exemple 37 094 € avec PASS 2024) ; cases 6NS/6NT/6NU,
  6RS, 6QS, 6OS (TNS), 6PS (plafond recalculé), 6QR (mutualisation, annuelle) ; TNS : 10 % du bénéfice dans la limite de
  8 PASS + 15 % sur la fraction entre 1 et 8 PASS ; fraction de 15 % neutralisée dans le plafond épargne retraite.
- Légifrance, CGI art. 154 bis II 1° (en vigueur au 11/12/2026) : Madelin : 10 % du bénéfice retenu dans la limite de 8 PASS
  + 15 % sur la fraction entre 1 et 8 PASS, ou 10 % du PASS.
- economie.gouv.fr tranches d'imposition (écrit le 27/02/2026) : barème revenus 2025 : 0 % jusqu'à 11 600 €, 11 % jusqu'à
  29 579 €, 30 % jusqu'à 84 577 €, 41 % jusqu'à 181 917 €, 45 % au-delà (par part) ; revalorisation 0,9 %.
Non repris (non vérifié aujourd'hui) : barème applicable aux revenus 2026 (loi de finances pour 2027), taux du PFU à la
sortie, année du PASS retenue pour le plafond Madelin (service-public F14709 non consultable le 11/12/2026).
"""
import sys, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/fr/plafond-per-deduction.html'
CHK = '11 décembre 2026'
PASS = {2024: 46368, 2025: 47100, 2026: 48060, 2027: 48900}
AB_MIN, AB_MAX = 509, 14555
BAR = [(11600, 0), (29579, .11), (84577, .30), (181917, .41), (float('inf'), .45)]


def per(r, v, tmi=.30, ab=True, oth=0, rep=0, conj=0, a70=False):
    a = min(r, min(AB_MAX, max(AB_MIN, r * .1))) if ab else 0
    base = r - a
    brut = max(PASS[2025] * .1, min(PASS[2025] * .8, base * .1))
    p = max(0, brut - oth) + rep + conj
    d = 0 if a70 else min(v, p)
    g = d * tmi
    return dict(a=a, base=base, brut=brut, p=p, d=d, g=g, cout=v - g, nd=max(0, v - p) if not a70 else v)


def ir(q):  # impôt brut d'une part, sans décote ni plafonnement
    t, lo = 0, 0
    for hi, rate in BAR:
        if q > lo: t += (min(q, hi) - lo) * rate
        lo = hi
    return t


def e(x, d=0):
    x = math.floor(x * 10 ** d + 0.5 + 1e-9) / 10 ** d  # arrondi comme toLocaleString (demi vers le haut)
    return f"{x:,.{d}f}".replace(',', ' ').replace('.', ',') + ' €'


E1 = per(50000, 4000)
E2 = per(25000, 3000, .11)
E3 = per(80000, 10000, rep=3000)
E4 = per(150000, 15000, .41)
E5 = per(450000, 40000, .45, ab=False)
E6 = per(60000, 10000, conj=4710)
E7 = per(42000, 6000, oth=1500)
E8 = per(50000, 4000, a70=True)
assert round(E1['g']) == 1200 and round(E1['brut']) == 4710
C = per(60000, 4000)
assert round(C['brut']) == 5400
assert round(E2['brut']) == 4710 and round(E5['brut']) == 37680 and E4['a'] == 14555
# franchissement de tranche : célibataire, 31 000 € de revenu imposable, versement 4 000 €
Q, V = 31000, 4000
GAIN_REEL = ir(Q) - ir(Q - V)

ex_rows = []
for lab, r, s, x in [
    ('Salarié, cas du calculateur', 50000, '4 000 € versés, TMI\u00a030\u00a0%', E1),
    ('Petit salaire : le plancher joue', 25000, '3 000 € versés, TMI\u00a011\u00a0%', E2),
    ('Rattrapage avec reliquat de 3 000 €', 80000, '10 000 € versés, TMI\u00a030\u00a0%', E3),
    ('Cadre, abattement plafonné', 150000, '15 000 € versés, TMI\u00a041\u00a0%', E4),
    ('Indépendant au maximum', 450000, '40 000 € versés, TMI\u00a045\u00a0%', E5),
    ('Couple : reliquat du conjoint', 60000, '10 000 € versés, TMI\u00a030\u00a0%', E6),
    ('Salarié avec PERO payé par l’employeur', 42000, '6 000 € versés, 1 500 € de PERO', E7),
]:
    ex_rows.append([lab, e(r), s, e(x['p']), e(x['d']), '<b>' + e(x['g']) + '</b>', e(x['cout'])])

years = []
for vy, py in [(2025, 2024), (2026, 2025), (2027, 2026), (2028, 2027)]:
    years.append([f'Versements {vy}', f'PASS {py} : {e(PASS[py])}', e(PASS[py] * .1), e(PASS[py] * .8),
                  f'{e(PASS[py] * 8)} de revenus'])

tmi_rows = [[f'{int(t * 100)} %', e(4000 * t), e(4000 - 4000 * t), e(10000 * t), e(10000 - 10000 * t)] for t in (0, .11, .30, .41, .45)]

rep_rows = [
    ['2026', 'plafond 2026 + reliquats 2023, 2024 et 2025', '3 ans (ancienne règle)'],
    ['2027', 'plafond 2027 + reliquats 2024, 2025 et 2026', '3 ans'],
    ['2028', 'plafond 2028 + reliquats 2025, 2026 et 2027', '3 ans'],
    ['2029', 'plafond 2029 + reliquats 2026, 2027 et 2028', '3 ans'],
    ['2030', 'plafond 2030 + reliquats 2026 à 2029', '4 ans'],
    ['2031', 'plafond 2031 + reliquats 2026 à 2030', '5 ans (régime complet)'],
]

bar_rows = [['Jusqu’à 11 600 €', '0 %'], ['De 11 601 € à 29 579 €', '11 %'], ['De 29 580 € à 84 577 €', '30 %'],
            ['De 84 578 € à 181 917 €', '41 %'], ['Plus de 181 917 €', '45 %']]

form = '''<form class="card" id="form" onsubmit="return false"><h2>Vos données</h2><label class="f"><span>Revenus d’activité 2025 (€)</span><input id="r" inputmode="decimal" value="50000"><small>Salarié : salaire net imposable 2025 (ligne 1AJ), avant l’abattement de 10 %. Indépendant : bénéfice imposable 2025.</small></label><label class="f"><span>Frais professionnels</span><select id="ab"><option value="f" selected>Abattement forfaitaire de 10 % (509 € à 14 555 €)</option><option value="n">Montant déjà net (frais réels déduits, ou bénéfice d’indépendant)</option></select></label><label class="f"><span>Versement envisagé sur le PER en 2026 (€)</span><input id="v" inputmode="decimal" value="4000"></label><label class="f"><span>Plafonds non utilisés de 2023, 2024 et 2025 (€)</span><input id="rep" inputmode="decimal" value="0"><small>Le total figure sur votre avis d’impôt 2026, rubrique épargne retraite.</small></label><label class="f"><span>Cotisations retraite d’entreprise 2025 (€)</span><input id="oth" inputmode="decimal" value="0"><small>PER obligatoire (PERO, ex-article 83), abondement de l’employeur sur PERECO. Elles réduisent le plafond. Laissez 0 si vous n’en avez pas.</small></label><label class="f"><span>Plafond non utilisé du conjoint ou partenaire de PACS (€)</span><input id="conj" inputmode="decimal" value="0"><small>Seulement si vous déclarez ensemble et cochez la case 6QR.</small></label><label class="f"><span>Votre tranche marginale d’imposition (TMI)</span><select id="tmi"><option value="0">0 %</option><option value="0.11">11 %</option><option value="0.30" selected>30 %</option><option value="0.41">41 %</option><option value="0.45">45 %</option></select></label><label class="chk"><input type="checkbox" id="a70"> J’ai 70 ans ou plus au moment du versement</label></form>'''

calc = '''function calc(){const r=Math.max(0,num('r')),ab=!$('ab')||$('ab').value==='f',a=ab?Math.min(r,Math.min(14555,Math.max(509,r*.1))):0,base=r-a,
 brut=Math.max(4710,Math.min(37680,base*.1)),oth=Math.max(0,num('oth')),p0=Math.max(0,brut-oth),rep=Math.max(0,num('rep')),cj=Math.max(0,num('conj')),
 p=p0+rep+cj,v=Math.max(0,num('v')),old=$('a70')&&$('a70').checked,t=+$('tmi').value,d=old?0:Math.min(v,p),g=d*t,nd=old?v:Math.max(0,v-p);
 const rows=[['Revenus retenus (après frais)',eur(base,0)],['Plafond 2026 de base (10 %, entre 4 710 € et 37 680 €)',eur(brut,0)]];
 if(oth)rows.push(['Moins cotisations d’entreprise','−'+eur(oth,0)]);
 if(rep)rows.push(['Plus reliquats 2023-2025',eur(rep,0)]);
 if(cj)rows.push(['Plus plafond du conjoint (6QR)',eur(cj,0)]);
 rows.push(['Plafond total disponible',eur(p,0),'t'],['Coût réel du versement',eur(v-g,0)],['Versement non déductible',eur(nd,0),nd>0?'neg':'']);
 return big('Économie d’impôt',eur(g,0),old?'aucune déduction à partir de 70 ans':'pour '+eur(d,0)+' déduits à '+pc(t,0))+kv(rows)+(old?'<p class="note">Depuis le 1er janvier 2026, les versements faits à partir de 70 ans ne sont plus déductibles.</p>':'')}'''

FAQ = [
    ("Quel est le plafond PER pour les versements 2026 ?",
     "10 % de vos revenus d’activité 2025, après frais professionnels. Il ne peut pas être inférieur à <b>4 710 €</b> ni supérieur à <b>37 680 €</b> (10 % et 80 % du PASS 2025 de 47 100 €). On y ajoute les plafonds non utilisés de 2023, 2024 et 2025."),
    ("Combien économise-t-on en versant 4 000 € sur un PER ?",
     "Avec une tranche marginale de 30 %, environ <b>1 200 €</b> d’impôt en moins, si les 4 000 € tiennent dans votre plafond et restent dans la tranche à 30 %. À 11 %, c’est 440 € ; à 41 %, 1 640 € ; à 45 %, 1 800 €. Non imposable, vous ne gagnez rien."),
    ("Où trouver mon plafond PER ?",
     "Sur votre avis d’impôt reçu en 2026 (sur les revenus 2025), rubrique épargne retraite. Il indique le plafond pour les cotisations versées en 2026, reliquats compris. Il est aussi dans votre espace particulier sur impots.gouv.fr."),
    ("Le report des plafonds non utilisés passe-t-il à 5 ans ?",
     "Oui, la loi de finances pour 2026 a porté le report de 3 à 5 ans, mais seulement pour les plafonds nés à partir de 2026. Pour vos versements 2026, vous utilisez toujours les reliquats de 2023, 2024 et 2025. Le report sur 5 années pleines ne joue qu’en 2031."),
    ("Puis-je utiliser le plafond de mon conjoint ?",
     "Oui, si vous êtes mariés ou pacsés et soumis à imposition commune. Il faut cocher la case 6QR de la déclaration chaque année. Vos plafonds s’additionnent et l’un peut déduire plus que son propre plafond."),
    ("Jusqu’à quand verser pour réduire l’impôt 2026 ?",
     "Les versements comptent pour l’année où ils sont faits. Pour les revenus 2026, il faut que l’argent soit versé au plus tard le 31 décembre 2026. Les assureurs et banques fixent souvent une date limite interne quelques jours avant : renseignez-vous."),
    ("Peut-on encore déduire des versements PER après 70 ans ?",
     "Non. Depuis le 1er janvier 2026, les versements faits à partir de 70 ans ne sont plus déductibles du revenu. Ils restent possibles, mais sans avantage fiscal à l’entrée."),
    ("Je suis indépendant : quel plafond ?",
     "Vous pouvez déduire du bénéfice : 10 % du bénéfice retenu dans la limite de 8 PASS, plus 15 % de la part du bénéfice comprise entre 1 et 8 PASS, avec un minimum de 10 % du PASS. Ce plafond « Madelin » est en général plus élevé que celui des salariés. Les versements vont alors en case 6OS et non 6NS."),
    ("Le PER est-il intéressant si je suis à 11 % ?",
     "Souvent peu. Vous économisez 11 € pour 100 € versés, mais à la sortie le capital issu des versements déduits sera imposé, peut-être à un taux plus élevé. À 11 %, un PER se défend surtout si vous pensez être non imposable à la retraite, ou en version sans déduction."),
    ("Que se passe-t-il si je dépasse mon plafond ?",
     "La part au-dessus n’est pas déductible cette année, et elle ne se reporte pas. Elle reste placée sur le PER et, à la sortie, cette part ne sera pas imposée comme un versement déduit."),
]

art = f'''<p>Pour des versements faits en 2026, le plafond de déduction PER est égal à <b>10 % de vos revenus d’activité 2025</b>, frais déduits, avec un minimum de 4 710 € et un maximum de 37 680 €. Les plafonds non utilisés de 2023, 2024 et 2025 s’ajoutent. Chaque euro déduit vous fait gagner votre taux marginal : 30 % pour la plupart des salariés imposables, soit 1 200 € pour 4 000 € versés.</p>

<h2 id="chiffres">Les chiffres 2026 en un coup d’œil</h2>
<p>Le <i>PASS</i> (plafond annuel de la Sécurité sociale) est un montant fixé chaque année par arrêté. Le fisc s’en sert pour borner le plafond PER : le minimum vaut 10 % du PASS de l’année précédente, le maximum 10 % de 8 PASS. Pour 2026, c’est le PASS 2025 qui compte.</p>
{table(['Année des versements', 'PASS de référence', 'Plafond minimum', 'Plafond maximum', 'Maximum atteint à partir de'], years)}
<p class="note">Le PASS 2027 (48 900 €) a été publié au Journal officiel du 28 novembre 2026 : il servira pour les versements faits en 2028.</p>
<p>Le plafond est personnel. Dans un foyer, chacun a le sien, calculé sur ses propres revenus. Un couple sans revenu pour l’un des deux a donc deux plafonds : celui de la personne qui travaille, et 4 710 € pour l’autre.</p>

<h2 id="calcul">Comment le fisc calcule votre plafond</h2>
<p>Prenons Camille, salariée. Son salaire net imposable 2025 est de 60 000 €. Elle prend l’abattement forfaitaire de 10 % pour frais professionnels : il reste 54 000 €. Son plafond pour 2026 est 10 % de cette somme, soit <b>{e(C['brut'])}</b>. Elle n’a ni reliquat ni PER d’entreprise : elle peut déduire jusqu’à 5 400 € cette année.</p>
<p>Son collègue à 50 000 € tombe sur un résultat qui étonne : 10 % de 45 000 € font 4 500 €, moins que le plancher. Son plafond est donc de 4 710 €. Avec l’abattement de 10 %, le plancher joue pour tout salaire 2025 jusqu’à environ 52 333 €.</p>
<p>La règle complète tient en quatre étapes :</p>
<ul>
<li>on prend les revenus d’activité 2025 : salaires après frais professionnels, ou bénéfices BIC, BNC, BA ;</li>
<li>on retient 10 %, sans dépasser 37 680 € (ce qui correspond à 376 800 € de revenus) et sans descendre sous 4 710 € ;</li>
<li>on retire les cotisations de retraite d’entreprise de 2025 : PER obligatoire (ex-« article 83 »), abondement de l’employeur sur un PERECO ;</li>
<li>on ajoute les plafonds non utilisés des années précédentes.</li>
</ul>
<p>L’abattement de 10 % n’est pas illimité. Sur les salaires 2025, il est d’au moins 509 € et d’au plus 14 555 €. Au-delà de 145 550 € de salaire, c’est donc 14 555 € qu’on retire, pas 10 %. Si vous avez opté pour les frais réels, choisissez « montant déjà net » dans le calculateur et saisissez votre salaire moins vos frais.</p>
<p>Le plafond PER est commun à plusieurs produits : PER individuel, mais aussi anciens PERP et contrats de type Préfon. Tout ce que vous versez dessus puise dans la même enveloppe.</p>

<h2 id="exemples">Exemples chiffrés pour 2026</h2>
<p>Tous les résultats viennent de la formule du calculateur. On suppose que le versement entier reste dans la même tranche d’impôt.</p>
<div id="ex-table">{table(['Situation', 'Revenus 2025', 'Versement et TMI', 'Plafond disponible', 'Déduit', 'Économie', 'Coût réel'], ex_rows)}</div>
<p>Avec 25 000 € de salaire, 10 % des revenus nets ne donnent que {e(E2['base'] * .1)}. Le plancher remonte le plafond à 4 710 €. Mais à 11 %, 3 000 € versés ne font gagner que {e(E2['g'])} : on bloque 3 000 € jusqu’à la retraite pour une économie modeste.</p>
<p>Le cadre à 150 000 € montre l’effet du plafond d’abattement : 10 % feraient 15 000 €, mais on ne retire que 14 555 €. Revenus retenus : {e(E4['base'])}, plafond {e(E4['brut'])}. Sur ses 15 000 € versés, {e(E4['nd'])} ne sont pas déductibles.</p>
<p>L’indépendant à 450 000 € de bénéfice dépasse 8 PASS : son plafond « salarié » est bloqué à 37 680 €. S’il verse 40 000 € en case 6NS, 2 320 € restent sans avantage. C’est pourquoi un indépendant déclare plutôt ses versements en déduction du bénéfice (voir plus bas).</p>
<p>Dernier cas, le salarié dont l’employeur verse 1 500 € par an sur un PER obligatoire. Son plafond de base de {e(E7['brut'])} tombe à {e(E7['p'])}. Sur 6 000 € versés, {e(E7['nd'])} ne sont pas déduits. Ce détail explique beaucoup d’écarts entre une simulation et l’avis d’impôt.</p>

<h2 id="tmi">L’économie dépend de votre tranche marginale</h2>
<p>La <i>tranche marginale d’imposition</i> (TMI) est le taux qui frappe le dernier euro de votre revenu imposable. Comme le versement PER est retiré du haut de votre revenu, c’est ce taux qui donne l’économie. Voici le barème appliqué aux revenus 2025, par part de quotient familial :</p>
{table(['Revenu imposable par part', 'Taux'], bar_rows)}
<p>Ce barème a été revalorisé de 0,9 % par la loi de finances pour 2026. Les versements faits en 2026 seront déduits des revenus 2026, imposés avec le barème que fixera la loi de finances pour 2027. Les seuils bougeront un peu ; les taux, en principe, non.</p>
{table(['TMI', 'Économie pour 4 000 €', 'Coût réel de 4 000 €', 'Économie pour 10 000 €', 'Coût réel de 10 000 €'], tmi_rows)}
<h3>Attention au versement qui « descend » d’une tranche</h3>
<p>Le calcul « versement × TMI » n’est juste que si tout le versement reste dans votre tranche. Prenons un célibataire (1 part) avec 31 000 € de revenu imposable. Il est à 30 %, mais seulement sur 1 421 € (au-dessus de 29 579 €). S’il verse 4 000 €, 1 421 € lui font gagner 30 % et les 2 579 € suivants seulement 11 %. Son économie réelle est d’environ <b>{e(GAIN_REEL)}</b>, pas 1 200 €. Avant un gros versement, regardez donc à combien vous êtes du seuil de votre tranche ; notre <a href="/fr/impot-revenu-2026.html">calculateur d’impôt sur le revenu</a> aide à le voir.</p>
<p>Un autre piège : la décote et les réductions d’impôt. Si votre impôt est déjà faible, ou effacé par un crédit d’impôt (emploi à domicile, garde d’enfant), la baisse de revenu imposable peut rapporter moins que prévu.</p>

<h2 id="report">Plafonds non utilisés : 3 ans pour l’instant, 5 ans à terme</h2>
<p>Si vous ne versez rien, ou moins que votre plafond, la différence n’est pas perdue tout de suite. Jusqu’ici, on pouvait la reporter sur les 3 années suivantes. La loi de finances pour 2026 (loi du 19 février 2026) a allongé ce délai à 5 ans.</p>
<p>Le point qui surprend beaucoup d’épargnants : l’allongement ne s’applique qu’aux plafonds nés à partir de 2026. Un reliquat de 2023 doit toujours être utilisé en 2026, sinon il disparaît. Le fisc a publié le calendrier de transition :</p>
{table(['Versements de', 'Enveloppe utilisable', 'Ancienneté maximale du reliquat'], rep_rows)}
<p>Quand vous versez, le fisc consomme d’abord le plafond de l’année, puis les reliquats en commençant par le plus ancien. Vous n’avez rien à choisir. Concrètement, si votre avis 2026 affiche un reliquat 2023, c’est cette année qu’il faut l’utiliser.</p>
<p>Exemple : avec 80 000 € de salaire, le plafond 2026 est de {e(E3['brut'])}. Avec 3 000 € de reliquats, l’enveloppe est de {e(E3['p'])}. Un versement de 10 000 € est entièrement déduit et fait gagner {e(E3['g'])} à 30 %.</p>

<h2 id="couple">Couple marié ou pacsé : la mutualisation</h2>
<p>Les époux et partenaires de PACS qui déclarent ensemble peuvent additionner leurs plafonds. Il suffit de cocher la case <b>6QR</b> de la déclaration de revenus, et ce choix se refait chaque année. Les reliquats de chacun entrent aussi dans le pot commun.</p>
<p>C’est utile quand un seul des deux épargne. Thomas gagne 60 000 € et a un plafond de {e(E6['brut'])}. Sa conjointe, sans revenu d’activité en 2025, a le plancher de 4 710 € qu’elle n’utilise pas. En mutualisant, Thomas peut déduire {e(E6['d'])} au lieu de 5 400 €, et le foyer gagne {e(E6['g'])} à 30 %. Sans la case 6QR, 4 600 € de son versement ne seraient pas déduits.</p>
<p>Les concubins (ni mariés ni pacsés) déclarent séparément : pas de mutualisation possible.</p>

<h2 id="tns">Indépendants : le plafond « Madelin »</h2>
<p>Un travailleur non salarié (artisan, commerçant, profession libérale) peut choisir de déduire ses versements PER de son bénéfice plutôt que de son revenu global. Le plafond est alors plus large :</p>
<ul>
<li>10 % du bénéfice imposable, retenu dans la limite de 8 PASS ;</li>
<li>plus 15 % de la part du bénéfice comprise entre 1 et 8 PASS ;</li>
<li>ou 10 % du PASS si c’est plus favorable.</li>
</ul>
<p>Avec un bénéfice de 60 000 € et un PASS de 48 060 € (valeur 2026), cela donne 6 000 € + 15 % × 11 940 € = 7 791 €, contre 6 000 € seulement avec la règle des salariés. Ces versements se déclarent en case 6OS (et 6OT, 6OU pour le conjoint ou une personne à charge). Ils réduisent ensuite le plafond « salarié » de l’année suivante, sauf la part des 15 %. Ce calculateur applique la règle des salariés : pour un indépendant, faites valider le montant par votre expert-comptable.</p>

<h2 id="pratique">Déclarer, sortir, et les nouveautés 2026</h2>
<p>Au printemps 2027, sur la déclaration des revenus 2026, vous indiquerez vos versements en case 6NS (PER individuel, PERECO, part volontaire du PERO) ou 6RS (anciens PERP, Préfon). L’organisme vous envoie une attestation avec le montant. Si le plafond imprimé sur l’avis vous semble faux, les cases 6PS à 6PU permettent de le recalculer.</p>
<p>L’économie n’arrive pas tout de suite : le prélèvement à la source ne voit pas le versement. Vous la touchez à l’été 2027, sous forme de remboursement ou d’un solde plus faible.</p>
<p>Trois changements de 2026 à connaître :</p>
<ul>
<li>depuis le 1er janvier 2026, les versements faits <b>à partir de 70 ans</b> ne sont plus déductibles ;</li>
<li>le report des plafonds non utilisés passe de 3 à 5 ans, avec la montée en charge décrite plus haut ;</li>
<li>les prélèvements sociaux sur les gains retirés d’un PER passent de 17,2 % à <b>18,6 %</b> depuis le 1er janvier 2026.</li>
</ul>
<p>N’oubliez pas l’autre face du PER : la déduction n’est qu’un report d’impôt. À la retraite, la part du capital ou de la rente qui vient de versements déduits sera imposée à l’impôt sur le revenu. Notre avis : le PER vaut surtout le coup à 30 % et plus, quand on s’attend à une tranche plus basse une fois retraité. À 0 % ou 11 %, une assurance-vie ou un livret garde plus de souplesse.</p>

<h2 id="faq" style="margin-top:22px">Questions fréquentes</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (vérifiées le {CHK}) : <a href="https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053542827" rel="nofollow">Légifrance – CGI art. 163 quatervicies</a> ; <a href="https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000047288764" rel="nofollow">CGI art. 154 bis</a> ; <a href="https://bofip.impots.gouv.fr/doctrine/pgp/1117-PGP" rel="nofollow">BOFiP BOI-IR-BASE-20-50-30 (report et mutualisation)</a> ; <a href="https://bofip.impots.gouv.fr/bofip/1124-PGP.html/identifiant=BOI-IR-BASE-20-50-20-20260217" rel="nofollow">BOFiP BOI-IR-BASE-20-50-20 (limites)</a> ; <a href="https://bofip.impots.gouv.fr/bofip/15111-PGP.html/ACTU-2026-00106" rel="nofollow">BOFiP actualité du 10/08/2026</a> ; <a href="https://www.service-public.gouv.fr/particuliers/actualites/A18841" rel="nofollow">Service-public.fr – PER : nouvelles règles 2026</a> ; <a href="https://entreprendre.service-public.gouv.fr/actualites/A17990" rel="nofollow">PASS 2025</a> ; <a href="https://entreprendre.service-public.gouv.fr/actualites/A15386" rel="nofollow">PASS 2026 et 2027</a> ; <a href="https://www.impots.gouv.fr/www2/fichiers/documentation/brochure/ir_2026/pdf_som/aide_memoire.pdf" rel="nofollow">impots.gouv.fr – aide-mémoire IR 2026</a> ; <a href="https://www.impots.gouv.fr/sites/default/files/formulaires/2041-gx/2026/2041-gx_5466.pdf" rel="nofollow">notice 2041-GX</a> ; <a href="https://www.economie.gouv.fr/particuliers/tranches-imposition-impot-revenu" rel="nofollow">economie.gouv.fr – barème</a>. Exemples calculés avec la formule de ce calculateur. Simulation indicative : le plafond qui fait foi est celui de votre avis d’impôt.</p>'''

out = build(P, 'Plafond PER 2026 : déduction (4 710 € à 37 680 €) et économie d’impôt',
            'Plafond de déduction PER pour les versements 2026 : 10 % des revenus 2025, de 4 710 € à 37 680 €, reliquats, mutualisation et économie selon votre TMI.',
            art, FAQ, form=form, calc=calc)
add_top(out, [('Par', 'Calculatrices Hong Life'), ('Vérifié le', CHK), ('Sources', 'CGI, BOFiP, impots.gouv.fr, Service-public.fr')],
        [('form', 'Calculateur'), ('chiffres', 'Les chiffres 2026'), ('calcul', 'Calcul du plafond'), ('exemples', 'Exemples chiffrés'),
         ('tmi', 'Économie et TMI'), ('report', 'Report 3 puis 5 ans'), ('couple', 'Mutualisation en couple'), ('tns', 'Indépendants'),
         ('pratique', 'Déclarer et nouveautés'), ('faq', 'Questions fréquentes')], 'Sur cette page',
        views=('#ex-table', 'fr'))
print(out)
for k, v in [('E1', E1), ('E2', E2), ('E3', E3), ('E4', E4), ('E5', E5), ('E6', E6), ('E7', E7), ('E8', E8)]: print(k, v)
print('gain reel 31000', GAIN_REEL)
