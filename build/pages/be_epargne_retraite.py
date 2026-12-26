"""Belgian retirement-savings page /be/calcul-epargne-retraite.html (2026-12-08).
Same calc as build/pages/retire_langs2.py (target = yearly amount / withdrawal rate; savings grow monthly:
b = b*(1+r/1200) + m). Examples use that formula (re-implemented below, cross-checked in Playwright against #out).
'0 %' and 'never reached' messages are fixed at deploy by build/patch_retire_never.py.
Official figures checked 8 Dec 2026 (SFP / sfpd.fgov.be, Wikifin by FSMA) — see the sources line."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/be/calcul-epargne-retraite.html'
CHK = '8 décembre 2026'


def years(E, w, S, m, r):
    t = E / (w / 100); i = r / 1200; b = S; k = 0
    while b < t and k < 1200: b = b * (1 + i) + m; k += 1
    return t, Decimal(k) / 12


def y1(x):
    v = str(x.quantize(Decimal('0.1'), ROUND_HALF_UP))
    return (v[:-2] if v.endswith('.0') else v).replace('.', ',')


def eur(x): return f"{round(x):,}".replace(',', ' ') + ' €'
def pct(x): return f'{x:g}'.replace('.', ',') + ' %'


X = [('Compléter de 500 € par mois', 6000, 4, 25000, 400, 4),
     ('Compléter de 800 € par mois', 9600, 4, 25000, 400, 4),
     ('Compléter de 1 000 € par mois', 12000, 4, 25000, 400, 4),
     ('Compléter de 1 500 € par mois', 18000, 4, 25000, 400, 4),
     ('1 000 € par mois, retrait prudent de 3,5 %', 12000, 3.5, 25000, 400, 4),
     ('1 000 € par mois en versant 700 €', 12000, 4, 25000, 700, 4),
     ('1 000 € par mois avec 2 % de rendement', 12000, 4, 25000, 400, 2),
     ('Valeurs par défaut du calculateur', 36000, 4, 45000, 900, 6)]
HEAD = ['Exemple', 'Complément par an', 'Retrait', 'Épargne actuelle', 'Versement mensuel', 'Rendement', 'Capital nécessaire', 'Années']
ROWS = []
for lab, E, w, S, m, r in X:
    t, k = years(E, w, S, m, r)
    ROWS.append([lab, eur(E), pct(w), eur(S), eur(m), pct(r), eur(t), y1(k)])

ART = '''<h2 id="legal">D’abord : que paiera la pension légale ?</h2>
<p>Le calculateur ne s’occupe que du <i>complément</i>, c’est-à-dire de ce qui manquera entre votre pension légale et le revenu dont vous aurez besoin. Il faut donc une idée, même grossière, du montant que versera le Service fédéral des Pensions (SFP).</p>
<p>Pour un salarié, le principe tient en une phrase. Chaque année de carrière compte pour 1/45 : le SFP prend le salaire brut de l’année (plafonné et revalorisé), le divise par 45 et en garde <b>60 %</b> au taux isolé, ou 75 % au taux ménage si votre conjoint n’a pas de revenus ou très peu. Une carrière complète, c’est donc 45 ans.</p>
<p>Un ordre de grandeur, sans les détails de revalorisation : quelqu’un qui a gagné en moyenne 3 500 € brut par mois pendant 45 ans, sous le plafond salarial, arrive à environ 2 100 € brut par mois au taux isolé (60 %) et 2 625 € au taux ménage (75 %). Avec 36 années seulement, on multiplie par 36/45 : 1 680 € au taux isolé. C’est un montant brut : les retenues sociales et le précompte professionnel viennent encore en déduction.</p>
''' + table(['Règle (pension de salarié)', 'Montant ou condition', 'À retenir'], [
    ['Pension minimum garantie, taux isolé', '1 881,92 € brut par mois', 'Pour une carrière complète, depuis le 1er septembre 2026. Réduite en proportion si la carrière est plus courte.'],
    ['Pension minimum garantie, taux ménage', '2 351,65 € brut par mois', 'Même règle, quand le conjoint n’a pas de pension propre suffisante.'],
    ['Accès au minimum (temps plein)', '30 ans de carrière d’au moins 208 jours + 5 000 jours de travail effectif', 'Les années à temps partiel ont une règle à part (156 jours par an, 3 120 jours effectifs).'],
    ['Âge légal', '65 ans (né avant 1960), 66 ans (né de 1960 à 1963), 67 ans (né à partir de 1964)', 'Le passage à 67 ans se fait en 2030.']]) + '''
<p>Le plus simple reste d’aller sur <b>mypension.be</b> avec votre carte d’identité ou itsme. Vous y voyez votre date de pension la plus proche, une estimation de la pension légale et, à part, ce que contiennent vos pensions complémentaires (assurance groupe, fonds de pension). Ce chiffre vaut mieux que n’importe quelle règle de trois.</p>

<h2 id="ex">Exemples avec des montants courants</h2><div id="examples">''' + table(HEAD, ROWS) + '''</div>
<p class="note">Calculé avec la formule de ce calculateur : capital nécessaire = complément annuel ÷ taux de retrait ; l’épargne rapporte chaque mois et reçoit le versement. Années arrondies à une décimale.</p>
<p>Trois choses sautent aux yeux. Passer de 4 % à 3,5 % de retrait demande près de 43 000 € de plus et deux ans et demi d’effort en plus. Un rendement de 2 % au lieu de 4 % ajoute neuf ans. Et verser 700 € au lieu de 400 € fait gagner sept ans. Des trois boutons, le versement mensuel est le seul que vous contrôlez vraiment.</p>

<h2 id="calcul">Comment le calculateur arrive à son chiffre</h2>
<p>Prenons la troisième ligne. Vous voulez 1 000 € de plus par mois, soit 12 000 € par an. Divisé par 4 %, cela donne <b>300 000 €</b>. C’est le capital qui, selon la règle des 4 %, devrait tenir une trentaine d’années.</p>
<p>Ensuite, le calculateur avance mois par mois. Les 25 000 € déjà épargnés rapportent 4 % par an, divisés par douze ; à la fin de chaque mois, il ajoute vos 400 €. Il recommence jusqu’à ce que le solde dépasse 300 000 €. Ici, il lui faut 320 mois, un peu moins de 27 ans. Si vous avez 40 ans aujourd’hui, vous y êtes vers 67 ans, pile à l’âge légal de la génération née après 1963.</p>
<p>La <b>règle des 4 %</b> vient d’études américaines sur des portefeuilles d’actions et d’obligations : on retire 4 % du capital la première année, puis le même montant adapté à l’inflation. Ce n’est pas une garantie. Pour quelqu’un qui arrête à 60 ans et qui doit tenir 30 à 35 ans, 3 à 3,5 % est plus raisonnable.</p>
<p>Le <b>rendement</b> à mettre dans le champ est un rendement réel, après inflation. Si votre fonds fait 6 % par an et que les prix montent de 2 %, tapez 4 %. Tout le résultat est alors exprimé en euros d’aujourd’hui : les 1 000 € par mois achèteront autant qu’aujourd’hui. Pour un livret d’épargne réglementé, le rendement réel est souvent proche de zéro, voire négatif ; pour un portefeuille mixte sur 20 ans, 2 à 4 % est une hypothèse honnête.</p>

<h2 id="piliers">Les trois piliers à la belge</h2>
<p>En Belgique, on parle de trois piliers. Le premier, c’est la pension légale du SFP (ou de l’INASTI pour les indépendants). Le deuxième, c’est la pension complémentaire liée au travail : l’assurance groupe ou le fonds de pension de l’employeur, et pour les indépendants la PLCI ou l’EIP. Le troisième, c’est ce que vous faites vous-même avec un avantage fiscal : l’épargne-pension et l’épargne à long terme.</p>
<p>Le calculateur ci-dessus correspond plutôt à un « quatrième pilier » : de l’épargne libre, sans avantage fiscal, mais disponible quand vous voulez. Avant de le remplir, regardez donc ce que les deux premiers piliers vont déjà verser, et retirez-le de votre besoin.</p>
''' + table(['Produit (3e pilier)', 'Plafond pour 2026', 'Réduction d’impôt', 'Taxation finale'], [
    ['Épargne-pension, plafond de base', '1 050 €', '30 %, soit au plus 315 €', 'Taxe anticipative de 8 % à 60 ans (contrat commencé avant 55 ans)'],
    ['Épargne-pension, plafond supérieur', '1 350 €', '25 % sur tout le versement, soit au plus 337,50 €', 'Idem'],
    ['Épargne à long terme (assurance-vie fiscale)', 'jusqu’à 2 450 €, selon vos revenus professionnels', '30 %, soit au plus 735 €', 'Taxe de 10 % à 60 ans (contrat conclu avant 55 ans)']]) + '''
<p>Le piège classique du double plafond : dès que vous versez plus de 1 050 €, c’est le taux de 25 % qui s’applique à tout le montant. Verser 1 100 € donne 275 € de réduction, moins que les 315 € obtenus avec 1 050 €. Soit on reste à 1 050 €, soit on monte jusqu’à 1 350 €, rien entre les deux. Le choix du plafond se fait chez votre banque ou votre assureur : demandez-le avant le dernier versement de l’année.</p>
<p>L’épargne-pension se fait de 18 ans jusqu’au 31 décembre de l’année de vos 64 ans, et il faut au moins dix ans de versements pour garder l’avantage. À 60 ans, la taxe anticipative de 8 % est prélevée sur la valeur du contrat ; les versements faits ensuite ne sont plus taxés à la sortie. Retirer avant 60 ans coûte cher : en général 33 %.</p>
<p>Un exemple de taxe anticipative, avec des chiffres ronds : si votre contrat vaut 20 000 € le jour de vos 60 ans, 1 600 € partent au fisc. Sur 30 ans de réductions à 315 €, soit 9 450 €, l’opération reste largement gagnante.</p>

<h2 id="groupe">L’assurance groupe : souvent oubliée dans le calcul</h2>
<p>Beaucoup d’employés ont une assurance groupe sans trop savoir ce qu’elle contient. Le capital est versé au départ à la pension légale, y compris anticipée, même si le règlement prévoit un autre âge. À 65 ans, il est taxé à 10 % ; si vous partez à 60 ans, le taux monte à 16,5 %. Un capital de 60 000 € à 65 ans laisse donc environ 54 000 € après cet impôt.</p>
<p>Ce capital peut couvrir une bonne partie du complément. Avec 54 000 € et un retrait de 4 %, vous tirez environ 2 160 € par an, 180 € par mois. Si vous visiez 800 € par mois, il vous reste 620 € à financer, soit 7 440 € par an et un objectif de 186 000 € au lieu de 240 000 €. Dans le calculateur, mettez simplement ces 7 440 € comme complément annuel.</p>

<h2 id="quand">Partir plus tôt : ce qui change en 2027</h2>
<p>La pension anticipée reste possible à 60 ans avec 44 années de carrière, à 61 ou 62 ans avec 43 années, et à partir de 63 ans avec 42 années. Jusqu’ici, une année comptait si elle contenait au moins 104 jours de travail ou assimilés. Pour une date de pension la plus proche à partir du 1er février 2027, il faudra 156 jours.</p>
<p>Nouveauté de la réforme : à partir de 2027, un malus s’applique à ceux qui partent avant l’âge légal sans remplir les conditions de carrière. Il dépend de l’année de naissance et vaut pour chaque année d’anticipation, de façon définitive.</p>
''' + table(['Année de naissance', 'Malus par année d’anticipation', 'Exemple : 2 ans plus tôt, pension de 2 000 €'], [
    ['1960 ou avant', '0 %', '2 000 €'],
    ['1961 à 1965', '2 %', '1 920 €'],
    ['1966 à 1974', '4 %', '1 840 €'],
    ['1975 ou après', '5 %', '1 800 €']]) + '''
<p>Pas de malus si vous avez au moins 35 années de carrière d’au moins 156 jours et au total 7 020 jours de travail, ou si vous pouviez déjà partir avant le 1er février 2027. Pour quelqu’un né en 1978 qui voudrait partir deux ans avant 67 ans sans ces conditions, la perte de 10 % doit être ajoutée au complément à financer : 200 € de plus par mois dans l’exemple, soit 2 400 € par an et 60 000 € de capital en plus avec la règle des 4 %.</p>

<h2 id="etsi">Et si… ?</h2>
''' + table(['Situation (objectif : 1 000 € de plus par mois)', 'Années pour y arriver'], [
    ['25 000 € aujourd’hui et 400 € par mois, rendement 4 %', y1(years(12000, 4, 25000, 400, 4)[1])],
    ['Même chose, mais 60 000 € déjà épargnés', y1(years(12000, 4, 60000, 400, 4)[1])],
    ['Même chose, mais rien de côté au départ', y1(years(12000, 4, 0, 400, 4)[1])],
    ['25 000 € et 400 € par mois, rendement 6 %', y1(years(12000, 4, 25000, 400, 6)[1])]]) + '''
<p>Démarrer avec 60 000 € au lieu de 25 000 € fait gagner plus de cinq ans. Partir de zéro en coûte près de cinq. Ces écarts sont la raison pour laquelle les conseillers répètent qu’il vaut mieux commencer à 35 ans avec peu qu’à 50 ans avec beaucoup.</p>

<h2 id="erreurs">Les erreurs qu’on voit souvent</h2>
<p><b>Mettre le revenu total au lieu du complément.</b> Si vous voulez vivre avec 2 800 € net et que la pension en apportera 1 900 €, le complément est de 900 € par mois, 10 800 € par an. L’objectif tombe de 840 000 € à 270 000 €.</p>
<p><b>Oublier l’inflation.</b> Un rendement « nominal » de 5 % dans le champ fait croire que 1 000 € dans 25 ans vaudront 1 000 € d’aujourd’hui. Ce ne sera pas le cas. Utilisez un rendement réel.</p>
<p><b>Compter deux fois l’épargne-pension.</b> Si vous la mettez dans l’épargne actuelle, ne l’ajoutez pas aussi au versement mensuel, et pensez à retirer la taxe de 8 % prélevée à 60 ans.</p>
<p><b>Prendre le brut pour du net.</b> Les montants du SFP sont bruts. Après les retenues sociales et le précompte professionnel, ce qui arrive sur le compte est plus bas. Comparez votre besoin en net avec une pension en net.</p>
<p><b>Négliger le logement.</b> Un prêt hypothécaire remboursé avant la pension change tout le calcul. Sans loyer à payer, le complément nécessaire est souvent bien plus modeste qu’on ne le pense.</p>
'''

FAQ = [
    ('Quel capital faut-il pour compléter sa pension de 1 000 € par mois ?', 'Avec la règle des 4 %, 12 000 € par an divisés par 0,04 donnent 300 000 €. Pour 500 € par mois, il faut 150 000 € ; pour 1 500 € par mois, 450 000 €. Avec un retrait plus prudent de 3,5 %, les 1 000 € par mois demandent environ 342 857 €.'),
    ('À quel âge peut-on prendre sa pension en Belgique ?', 'L’âge légal est de 66 ans pour les personnes nées de 1960 à 1963 et de 67 ans pour celles nées à partir de 1964. La pension anticipée est possible à 60 ans avec 44 années de carrière, à 61 et 62 ans avec 43 années et à partir de 63 ans avec 42 années.'),
    ('Combien vaut la pension minimum en 2026 ?', 'Pour un salarié avec une carrière complète, 1 881,92 € brut par mois au taux isolé et 2 351,65 € au taux ménage, montants en vigueur depuis le 1er septembre 2026. Il faut au moins 30 années de carrière d’au moins 208 jours et 5 000 jours de travail effectif.'),
    ('Comment est calculée la pension de salarié ?', 'Chaque année de carrière compte pour 1/45 du salaire brut de l’année, plafonné et revalorisé. On en prend 60 % au taux isolé ou 75 % au taux ménage. Avec un salaire moyen de 3 500 € brut et 45 ans de carrière, cela fait environ 2 100 € brut par mois au taux isolé.'),
    ('Combien verser en épargne-pension en 2026 ?', 'Soit 1 050 €, avec 30 % de réduction d’impôt (315 €), soit 1 350 €, avec 25 % sur tout le versement (337,50 €). Entre les deux, vous perdez de l’argent : 1 100 € ne rapportent que 275 €.'),
    ('Qu’est-ce que la taxe anticipative de 8 % ?', 'C’est l’impôt prélevé sur votre épargne-pension le jour de vos 60 ans, sur la valeur du contrat. Si le contrat a commencé après 55 ans, elle tombe au dixième anniversaire du contrat. Les versements faits après 60 ans restent déductibles et ne sont plus taxés à la sortie.'),
    ('Qu’est-ce que le malus pension à partir de 2027 ?', 'Une réduction définitive de la pension si vous partez avant l’âge légal sans 35 années de carrière d’au moins 156 jours et 7 020 jours au total. Elle vaut 2 % par année d’anticipation pour les personnes nées de 1961 à 1965, 4 % de 1966 à 1974 et 5 % à partir de 1975.'),
    ('Comment est taxée l’assurance groupe ?', 'Le capital du deuxième pilier est versé au départ à la pension légale. Il est taxé à 10 % à 65 ans et à 16,5 % si vous partez à 60 ans. Le montant de vos réserves figure sur mypension.be.'),
    ('Quel rendement mettre dans le calculateur ?', 'Un rendement réel, après inflation. Pour un portefeuille mixte sur une longue durée, 2 à 4 % est une hypothèse raisonnable ; la valeur par défaut de 6 % est optimiste. Un livret d’épargne réglementé rapporte souvent moins que l’inflation.'),
    ('Épargne-pension ou épargne à long terme : laquelle choisir ?', 'D’abord l’épargne-pension : plafond de 1 050 ou 1 350 €, taxe finale de 8 %. L’épargne à long terme passe par une assurance-vie, avec un plafond qui peut aller jusqu’à 2 450 € en 2026 selon vos revenus professionnels et une taxe de 10 % à 60 ans. Les deux peuvent se cumuler si votre budget le permet.'),
]

SRC = ('Sources (vérifiées le ' + CHK + ') : <a href="https://www.sfpd.fgov.be/fr/age-de-la-pension/quand" rel="nofollow">SFP – quand puis-je prendre ma pension ?</a> ; '
       '<a href="https://www.sfpd.fgov.be/fr/montant-de-la-pension/calcul/types-de-pensions/salaries" rel="nofollow">SFP – calcul de la pension de salarié</a> ; '
       '<a href="https://www.sfpd.fgov.be/fr/montant-de-la-pension/calcul/minimum-garanti-de-pension" rel="nofollow">SFP – pension minimum garantie</a> ; '
       '<a href="https://www.sfpd.fgov.be/fr/montant-de-la-pension/calcul/malus-pension" rel="nofollow">SFP – malus pension</a> ; '
       '<a href="https://www.wikifin.be/fr/impots-emploi-et-revenus/declaration-dimpots/reductions-fiscales/lepargne-pension" rel="nofollow">Wikifin (FSMA) – l’épargne-pension</a> ; '
       '<a href="https://www.wikifin.be/fr/pension-et-preparation-de-la-retraite/epargne-pension/comment-votre-epargne-pension-est-elle-taxee" rel="nofollow">Wikifin – taxation de l’épargne-pension</a> ; '
       '<a href="https://www.wikifin.be/fr/pension-et-preparation-de-la-retraite/epargne-pension/quest-ce-quun-fonds-depargne-pension" rel="nofollow">Wikifin – fonds d’épargne-pension</a> ; '
       '<a href="https://www.wikifin.be/fr/impots-emploi-et-revenus/declaration-dimpots/reductions-fiscales/reduction-pour-lepargne-long-terme" rel="nofollow">Wikifin – épargne à long terme</a> ; '
       '<a href="https://www.wikifin.be/fr/pension-et-preparation-de-la-retraite/pension-complementaire/la-pension-complementaire-des-6" rel="nofollow">Wikifin – pension complémentaire</a>. '
       'Exemples calculés avec la formule de ce calculateur. Information générale, pas un conseil financier.')

SUM = ('<b>En bref :</b> divisez le complément annuel dont vous aurez besoin par 4 %. Pour <b>1 000 € de plus par mois</b> (12 000 € par an), '
       'il faut <b>300 000 €</b>. L’âge légal de la pension est de 66 ans (nés de 1960 à 1963) et de 67 ans (nés dès 1964) ; '
       'en 2026, l’épargne-pension donne droit à 30 % de réduction jusqu’à 1 050 € ou 25 % jusqu’à 1 350 €.')


def main():
    art = (ART + '<h2 id="faq" style="margin-top:22px">Questions fréquentes</h2>' +
           ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'<p class="note">{SRC}</p>')
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, 'Calcul épargne retraite 2026 (Belgique) : quel capital pour compléter sa pension ?',
                'Quel capital pour compléter la pension légale ? Règle des 4 %, âge légal 66/67 ans, pension minimum 2026, épargne-pension 1 050/1 350 €, malus 2027 et exemples.',
                art, FAQ)
    add_top(out, [('Par', 'Calculateurs Hong Life'), ('Vérifié le', CHK), ('Sources', 'SFP, Wikifin (FSMA)')],
            [('form', 'Calculateur'), ('legal', 'Pension légale'), ('ex', 'Exemples'), ('calcul', 'Comment ça se calcule'),
             ('piliers', 'Les trois piliers'), ('groupe', 'Assurance groupe'), ('quand', 'Partir plus tôt'),
             ('etsi', 'Et si… ?'), ('erreurs', 'Erreurs fréquentes'), ('faq', 'Questions fréquentes')],
            'Sur cette page', ('#examples', 'fr'))
    print(out)


if __name__ == '__main__':
    main()
