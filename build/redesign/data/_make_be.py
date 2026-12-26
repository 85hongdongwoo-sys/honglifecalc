"""벨기에(/be/) 나라 데이터 만들기 (2026-12-23) — 프랑스 파일(fr.json, 프랑스어 틀)을 틀로 읽어 벨기에 프랑스어로 바꿔 be.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_be.py
/be/ 페이지는 모두 프랑스어(html lang="fr-BE") — 화면 글자도 모두 프랑스어(벨기에식 낱말: GSM, TVAC/HTVA, ONSS, SPF, pécule, préavis).
/be/ 폴더의 계산기 18개 + 공공 지원 안내 1개만 분야에 넣음(엔진이 /be/ 만 읽음 — 기존 첫 화면의 프랑스(/fr/) 링크는 분야에 안 들어감).
시험: build/exams/be/ 의 플랑드르 의대·치대 입학시험은 ready.json 에 없어 '준비 중'."""
import copy, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'fr.json'), encoding='utf-8'))
D = {}
NB = '\u00a0'

D.update({
    'cc': 'be', 'lang': 'fr-BE', 'country': 'Belgique', 'flag': '🇧🇪', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'fr-BE',
    '_note': 'Belgique en français (/be/, html lang fr-BE). Généré par data/_make_be.py',
    'cat_dir': 'categorie', 'exam_dir': 'examens', 'notices_slug': 'nouveautes.html', 'faq_slug': 'questions-frequentes.html',
    # 첫 화면 예시 숫자: 벨기에 페이지 표기(2 500 €) — 띄어쓰기(줄바꿈 없는 칸)
    'thousands_sep': NB,
    'label_inline_fix': True,
    'bar': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'car', 'tools', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'stock': '/en/money/', 'health': '/en/health/', 'baby': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/',
                'tech': '/en/tech/', 'conv': '/en/convert/', 'games': '/en/sports/', 'ai': '/en/ai/', 'biz': '/en/biz/'},
    # 벨기에에서 많이 쓰는 순서(지시대로): 왓츠앱 → 페이스북 → 메신저 → 링크드인 → 링크 복사
    'share': ['whatsapp', 'facebook', 'messenger', 'linkedin', 'copy'],
    'visitors_api': None,
    'news': [],
    'cards': {},
    'medical_cats': ['health', 'baby'],
    'medical_note': B['medical_note'],
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'stock'],
    'legal_note': 'Montants estimés, sans garantie – ce n’est pas un conseil fiscal, juridique ni financier. Les règles et les montants changent : en cas de doute, vérifiez auprès du SPF Finances, du SPF Emploi, de l’ONSS, de votre secrétariat social ou de l’organisme concerné.',
})

# ------------------------------------------------------------------ 분야 넣기 (/be/ 페이지 19개 전부 직접 지정)
D['rules'] = [['/be/benefits/', 'benefits'], ['/be/examens/', 'exam']]
D['example_prefixes'] = []
OV = {
    'gw': ['salaire-brut-net', 'calcul-preavis-licenciement', 'calcul-salaire-minimum', 'calcul-heures-supplementaires', 'calcul-pecule-vacances'],
    'tax': ['calcul-tva'],
    'estate': ['calcul-droits-enregistrement'],
    'save': ['calcul-epargne-retraite', 'calcul-objectif-epargne', 'epargne-de-precaution'],
    'stock': ['calcul-interets-composes'],
    'money': ['calcul-remboursement-dette', 'budget-50-30-20', 'calcul-inflation'],
    'car': ['calcul-cout-carburant'],
    'tools': ['calcul-consommation-electrique', 'calcul-nombre-de-jours'],
}
D['overrides'] = {'/be/%s.html' % f: cid for cid, fs in OV.items() for f in fs}
D['overrides']['/be/benefits/'] = 'benefits'

# 카드·목록에 보일 짧은 이름 ('calculateur' 낱말 없이, 사람들이 실제로 찾는 짧은 말)
D['label_names'] = {
    '/be/salaire-brut-net.html': 'Salaire brut → net 2026',
    '/be/calcul-preavis-licenciement.html': 'Préavis de licenciement',
    '/be/calcul-salaire-minimum.html': 'Salaire minimum (RMMMG) 2026',
    '/be/calcul-heures-supplementaires.html': 'Heures supplémentaires : sursalaire',
    '/be/calcul-pecule-vacances.html': 'Pécule de vacances employé',
    '/be/calcul-tva.html': 'TVA : HTVA ↔ TVAC',
    '/be/benefits/': 'Aides publiques en Belgique',
    '/be/calcul-droits-enregistrement.html': 'Droits d’enregistrement 2026',
    '/be/calcul-epargne-retraite.html': 'Épargne pour la retraite',
    '/be/calcul-objectif-epargne.html': 'Objectif d’épargne',
    '/be/epargne-de-precaution.html': 'Épargne de précaution',
    '/be/calcul-interets-composes.html': 'Intérêts composés',
    '/be/calcul-remboursement-dette.html': 'Rembourser une dette',
    '/be/budget-50-30-20.html': 'Budget 50/30/20',
    '/be/calcul-inflation.html': 'Inflation et pouvoir d’achat',
    '/be/calcul-cout-carburant.html': 'Coût du carburant par trajet',
    '/be/calcul-consommation-electrique.html': 'Consommation d’un appareil électrique',
    '/be/calcul-nombre-de-jours.html': 'Jours entre deux dates',
}

# 공식 기관 바로가기 — 벨기에 페이지 본문에 이미 걸려 있는 공식 주소 위주 (이 작업 환경에서는 열어 보지 못함, 검토 때 확인)
SPF_PREAVIS = ['SPF Emploi – délais de préavis', 'https://emploi.belgique.be/fr/themes/contrats-de-travail/fin-du-contrat-de-travail/fin-du-contrat-duree-indeterminee-11']
SPF_DUREE = ['SPF Emploi – durée du travail et sursalaire', 'https://emploi.belgique.be/fr/themes/reglementation-du-travail/duree-du-travail-et-temps-de-repos/duree-du-travail-et-diminution']
CNT = ['CNT – montants des CCT (salaire minimum)', 'https://cnt-nar.be/fr/documents/montants-des-cct']
VAC = ['Sécurité sociale – vacances annuelles', 'https://www.socialsecurity.be/citizen/fr/conges-credit-temps-et-interruption-de-carriere/vacances-annuelles']
FIN_TAUX = ['SPF Finances – taux d’imposition', 'https://fin.belgium.be/fr/particuliers/declaration-impot/revenus/taux-imposition']
FIN_TVA = ['SPF Finances – taux de TVA (chauffage)', 'https://fin.belgium.be/fr/particuliers/habitation/construire-renover/renover/modification-taux-tva-installations-combustibles']
WAL_TVA = ['Wallonie – TVA réduite pour la rénovation', 'https://www.wallonie.be/fr/demarches/beneficier-dun-taux-reduit-de-tva-pour-les-travaux-de-renovation-de-ma-maison']
BELGIUM = ['belgium.be – portail officiel', 'https://www.belgium.be']
ONEM = ['ONEM – chômage', 'https://www.onem.be']
INAMI = ['INAMI – soins de santé', 'https://www.inami.fgov.be']
MYPENSION = ['MyPension', 'https://www.mypension.be']
SFP_AGE = ['SFP – âge de la pension', 'https://www.sfpd.fgov.be/fr/age-de-la-pension/quand']
SFP_MIN = ['SFP – pension minimum garantie', 'https://www.sfpd.fgov.be/fr/montant-de-la-pension/calcul/minimum-garanti-de-pension']
WIKI_EP = ['Wikifin – l’épargne-pension', 'https://www.wikifin.be/fr/impots-emploi-et-revenus/declaration-dimpots/reductions-fiscales/lepargne-pension']
WIKI_TAEG = ['Wikifin – le TAEG', 'https://www.wikifin.be/fr/thematiques/emprunter/credits-la-consommation/taeg']
WIKI_CRED = ['Wikifin – les sortes de crédits', 'https://www.wikifin.be/fr/budget-payer-emprunter-et-assurer/pret-et-credit/les-differentes-sortes-de-prets-ou-credits-0']
WIKI_MED = ['Wikifin – médiation de dettes', 'https://www.wikifin.be/fr/budget-payer-emprunter-et-assurer/pret-et-credit/comment-rembourser-un-emprunt-ou-un-credit/que']
BNB = ['BNB – Centrale des crédits aux particuliers', 'https://www.nbb.be/en/central-credit-registers/icr/about-icr']
PLAN = ['Bureau fédéral du Plan – prévisions d’inflation', 'https://www.plan.be/en/data/consumer-price-index-inflation-forecasts']
WAL_IMMO = ['Wallonie – fiscalité immobilière', 'https://wallonie.be/fr/vivre-en-wallonie/habitat-et-energie/fiscalite-immobiliere']
VL_IMMO = ['Flandre – taux réduit habitation unique (vlaanderen.be)', 'https://www.vlaanderen.be/belastingen-en-begroting/vlaamse-belastingen/registratiebelasting/verkooprecht/tarieven-in-het-verkooprecht/verlaagd-tarief-in-het-verkooprecht-voor-de-aankoop-van-de-enige-eigen-woning']
VL_EXAM = ['Flandre – examen d’admission (vlaanderen.be)', 'https://www.vlaanderen.be/onderwijs-en-vorming/toelatingsexamens/voorbereiden/proefexamen']

D['folds_default'] = [['Travail et salaire', [SPF_PREAVIS, CNT]], ['Impôts', [FIN_TAUX]], ['Services publics', [BELGIUM, ONEM, MYPENSION]]]


def cat(cid, slug, name, scope, desc, about, ex, subcats=(), examples=(), folds=None, exam=False):
    c = {'id': cid, 'slug': slug, 'name': name, 'icon': 'ic-%s.svg' % cid, 'scope': scope, 'desc': desc, 'about': about, 'ex': ex,
         'subcats': [list(x) for x in subcats], 'examples': [list(x) for x in examples]}
    if exam:
        c['exam'] = True
    if folds:
        c['folds'] = folds
    return c


ic = {c['id']: c['icon'] for c in B['categories']}
D['categories'] = [
    cat('gw', 'travail-et-salaire', 'Travail et salaire', 'local',
        'Salaire brut en net, préavis de licenciement, salaire minimum, heures supplémentaires et pécule de vacances – règles 2026.',
        'Des calculs pour les salariés en Belgique : passez du brut au net après ONSS et précompte professionnel, estimez votre délai de préavis selon le statut unique, convertissez le salaire minimum (RMMMG) en taux horaire, calculez le sursalaire des heures supplémentaires et le double pécule de vacances d’un employé.',
        'brut en net, préavis',
        [['Brut et net', 'brut-net'], ['Préavis', 'preavis'], ['Salaire minimum', 'salaire-minimum'], ['Heures sup.', 'heures-supp'], ['Pécule', 'pecule']], [],
        [['Contrat et préavis', [SPF_PREAVIS]], ['Temps de travail', [SPF_DUREE]], ['Salaires et vacances', [CNT, VAC]]]),
    cat('tax', 'tva-et-impots', 'TVA et impôts', 'local',
        'Passer d’un prix HTVA à un prix TVAC et inversement, aux taux belges de 21 %, 12 % et 6 %.',
        'Des calculs fiscaux fondés sur les règles du SPF Finances : ajoutez la TVA à un prix hors TVA ou retrouvez la TVA comprise dans un prix TVAC, aux taux de 21 %, 12 % et 6 %. Le précompte professionnel sur le salaire se trouve dans « Travail et salaire ».',
        'TVA, HTVA',
        [['TVA', 'tva']], [],
        [['Impôts', [FIN_TAUX]], ['TVA réduite', [FIN_TVA, WAL_TVA]], ['Services publics', [BELGIUM]]]),
    cat('benefits', 'aides-et-allocations', 'Aides et allocations', 'local',
        'Allocations familiales, congé de maternité, chômage, pension et logement : les aides belges et les sites officiels.',
        'Un guide des principales aides publiques en Belgique – allocations familiales, congé de maternité, chômage, pension et aides au logement – avec le site officiel de chaque organisme. Vérifiez toujours vos droits auprès de l’organisme concerné.',
        'allocations familiales, chômage',
        [['Aides', 'benefits']], [],
        [['Chômage', [ONEM]], ['Santé et maternité', [INAMI]], ['Pension', [MYPENSION, SFP_AGE]]]),
    cat('estate', 'logement-et-immobilier', 'Logement et immobilier', 'local',
        'Droits d’enregistrement sur l’achat d’un logement en Wallonie, à Bruxelles ou en Flandre.',
        'Des calculs pour acheter un logement en Belgique : estimez les droits d’enregistrement selon la Région (Wallonie, Bruxelles-Capitale ou Flandre) et votre situation, avant de signer le compromis.',
        'droits d’enregistrement',
        [['Droits d’enregistrement', 'enregistrement']], [],
        [['Wallonie', [WAL_IMMO]], ['Flandre', [VL_IMMO]], ['Services publics', [BELGIUM]]]),
    cat('save', 'epargne-et-pension', 'Épargne et pension', 'local',
        'Épargne pour la retraite, objectif d’épargne et épargne de précaution.',
        'Des calculs d’épargne : quel capital pour compléter votre pension légale, combien mettre de côté chaque mois pour atteindre un objectif et quel coussin garder pour les imprévus.',
        'épargne-pension, objectif',
        [['Pension', 'retraite'], ['Objectif', 'objectif'], ['Précaution', 'precaution']], [],
        [['Pension légale', [MYPENSION, SFP_AGE]], ['Pension minimum', [SFP_MIN]], ['Épargne-pension', [WIKI_EP]]]),
    cat('money', 'credit-et-budget', 'Crédit et budget', 'local',
        'Rembourser une dette ou un crédit, répartir son budget en 50/30/20 et mesurer l’effet de l’inflation.',
        'Des calculs de budget et de crédit : en combien de mois rembourser un crédit renouvelable ou une carte selon le TAEG, comment répartir son salaire net avec la règle 50/30/20 et ce que l’inflation fait aux prix et à votre épargne.',
        'dette, budget, inflation',
        [['Dette', 'dette'], ['Budget', 'budget'], ['Inflation', 'inflation']], [],
        [['Crédit', [WIKI_TAEG, WIKI_CRED]], ['Difficultés', [WIKI_MED, BNB]], ['Inflation', [PLAN]]]),
    cat('biz', 'independants', 'Indépendants', 'local',
        'Des calculs pour les indépendants et les petites entreprises.',
        'Des calculs pour les indépendants et les petites entreprises. Nos calculs belges pour indépendants sont en préparation – en attendant, voyez la bibliothèque complète.',
        'indépendant'),
    cat('car', 'auto-et-carburant', 'Auto et carburant', 'local',
        'Le coût en carburant d’un trajet et la part de chaque passager.',
        'Des calculs pour la voiture : le coût en carburant d’un trajet selon la distance, la consommation en litres aux 100 km et le prix du litre, et ce que paie chaque passager si vous partagez les frais.',
        'carburant, trajet',
        [['Carburant', 'carburant']], []),
    cat('tools', 'vie-quotidienne', 'Vie quotidienne', 'local',
        'Consommation électrique d’un appareil et nombre de jours entre deux dates.',
        'Des outils pour la vie de tous les jours : le coût d’un appareil électrique par jour, par mois et par an selon sa puissance et le prix du kWh, et le nombre de jours, de semaines et de jours ouvrables entre deux dates.',
        'électricité, jours',
        [['Électricité', 'electrique'], ['Dates', 'jours']], []),
    cat('exam', 'examens', 'Examens', 'local',
        'Examen d’entrée en médecine et en dentisterie (Flandre) : questions officielles et corrigé – en préparation.',
        'Les questions et corrigés officiels des examens d’entrée en Belgique. Chaque épreuve est vérifiée par rapport à la source officielle avant d’être mise en ligne ici.',
        'examen d’entrée', [], [],
        [['Examen d’admission', [VL_EXAM]], ['Services publics', [BELGIUM]], ['Santé', [INAMI]]], exam=True),
    cat('stock', 'placements', 'Placements', 'common',
        'Intérêts composés sur un capital de départ avec des versements mensuels.',
        'Des calculs de placement : voyez comment un capital de départ et des versements réguliers grandissent avec les intérêts composés. Les rendements passés ne garantissent pas les rendements futurs.',
        'intérêts composés', [], [],
        [['Épargne-pension', [WIKI_EP]], ['Crédit et TAEG', [WIKI_TAEG]], ['Inflation', [PLAN]]]),
    cat('health', 'sante-et-bien-etre', 'Santé et bien-être', 'common', 'IMC, calories, sommeil, course à pied et bien-être.',
        'Des calculs de santé et de bien-être. Les résultats sont indicatifs et ne remplacent pas l’avis de votre médecin.', 'IMC, calories'),
    cat('baby', 'grossesse-et-enfants', 'Grossesse et enfants', 'common', 'Date d’accouchement, ovulation et calculs pour les enfants.',
        'Des calculs pour la grossesse et les enfants.', 'accouchement, ovulation'),
    cat('math', 'maths', 'Maths', 'common', 'Pourcentages, fractions, géométrie, équations et statistiques.',
        'Des calculs de maths avec chaque étape détaillée.', 'pourcentage, fractions'),
    cat('sci', 'sciences', 'Sciences', 'common', 'Physique et chimie : loi d’Ohm, masse volumique, force et plus.',
        'Des calculs de physique et de chimie avec les formules.', 'loi d’Ohm'),
    cat('tech', 'informatique', 'Informatique', 'common', 'Conversion d’octets, mots de passe et outils techniques.',
        'Des outils techniques : octets, mots de passe, encodage et plus.', 'octets, mot de passe'),
    cat('conv', 'conversions', 'Conversions', 'common', 'Longueurs, poids, températures et tailles à convertir.',
        'Des convertisseurs d’unités pour tous les jours.', 'km, kg'),
    cat('games', 'jeux-et-sport', 'Jeux et sport', 'common', 'Statistiques sportives, probabilités et petits jeux dans le navigateur.',
        'Des calculs de sport et de jeux qui fonctionnent directement dans le navigateur.', 'football, probabilités'),
    cat('ai', 'ia-et-entreprise', 'IA et entreprise', 'common', 'Coût des outils d’intelligence artificielle et calculs pour l’entreprise.',
        'Des calculs sur le coût des outils d’IA et d’autres chiffres pour l’entreprise.', 'coût de l’IA'),
]
for c in D['categories']:
    c['icon'] = ic.get(c['id'], c['icon'])

# ------------------------------------------------------------------ 첫 화면 묶음
Z = lambda f: '/be/%s.html' % f  # noqa
D['seasons'] = [
    {'months': [11, 12, 1], 'title': 'Fin d’année · budget et nouveaux montants 2027', 'sd': 'Ce que l’on vérifie le plus en ce moment',
     'items': [Z('salaire-brut-net'), Z('budget-50-30-20'), Z('calcul-consommation-electrique'), Z('calcul-nombre-de-jours')]},
    {'months': [2, 3, 4], 'title': 'Printemps · nouveaux montants au 1er avril', 'sd': 'Ce que l’on vérifie le plus en ce moment',
     'items': [Z('calcul-salaire-minimum'), Z('calcul-heures-supplementaires'), Z('salaire-brut-net'), Z('calcul-tva')]},
    {'months': [5, 6, 7], 'title': 'Pécule de vacances et départs en été', 'sd': 'Ce que l’on vérifie le plus en ce moment',
     'items': [Z('calcul-pecule-vacances'), Z('calcul-cout-carburant'), Z('calcul-objectif-epargne'), Z('calcul-nombre-de-jours')]},
    {'months': [8, 9, 10], 'title': 'Rentrée · budget et épargne', 'sd': 'Ce que l’on vérifie le plus en ce moment',
     'items': [Z('budget-50-30-20'), Z('epargne-de-precaution'), Z('calcul-remboursement-dette'), Z('calcul-epargne-retraite')]},
]
D['pick'] = None
D['topics'] = [
    {'name': 'Mon salaire', 'icon': 'ic-gw.svg', 'items': [Z('salaire-brut-net'), Z('calcul-salaire-minimum'), Z('calcul-heures-supplementaires'), Z('calcul-pecule-vacances')]},
    {'name': 'Quitter son emploi', 'icon': 'ic-benefit.svg', 'items': [Z('calcul-preavis-licenciement'), '/be/benefits/', Z('epargne-de-precaution')]},
    {'name': 'Acheter un logement', 'icon': 'ic-estate.svg', 'items': [Z('calcul-droits-enregistrement'), Z('calcul-objectif-epargne'), Z('calcul-tva')]},
    {'name': 'Épargner', 'icon': 'ic-save.svg', 'items': [Z('calcul-epargne-retraite'), Z('calcul-interets-composes'), Z('calcul-objectif-epargne'), Z('epargne-de-precaution')]},
    {'name': 'Budget au quotidien', 'icon': 'ic-money.svg', 'items': [Z('budget-50-30-20'), Z('calcul-remboursement-dette'), Z('calcul-inflation'), Z('calcul-consommation-electrique')]},
]
D['flows'] = [
    {'title': 'Comprendre son salaire', 'items': [Z('salaire-brut-net'), Z('calcul-heures-supplementaires'), Z('calcul-pecule-vacances')]},
    {'title': 'Fin de contrat', 'items': [Z('calcul-preavis-licenciement'), '/be/benefits/', Z('epargne-de-precaution')]},
    {'title': 'Salaire minimum', 'items': [Z('calcul-salaire-minimum'), Z('salaire-brut-net'), Z('budget-50-30-20')]},
    {'title': 'Acheter un logement', 'items': [Z('calcul-objectif-epargne'), Z('calcul-droits-enregistrement'), Z('calcul-tva')]},
    {'title': 'Préparer sa pension', 'items': [Z('calcul-interets-composes'), Z('calcul-epargne-retraite'), Z('calcul-inflation')]},
    {'title': 'Sortir des dettes', 'items': [Z('budget-50-30-20'), Z('calcul-remboursement-dette')]},
    {'title': 'Dépenses de la maison', 'items': [Z('calcul-consommation-electrique'), Z('calcul-cout-carburant'), Z('calcul-nombre-de-jours')]},
]

# ------------------------------------------------------------------ 화면 글자 (프랑스 틀 → 벨기에 프랑스어)
S = copy.deepcopy(B['s'])
S.update({
    'search_main_ph': 'ex. brut en net, préavis',
    'main_h1_html': '<em>Calculs</em> pour la Belgique 2026',
    'main_lead': 'Salaire brut-net, préavis, pécule de vacances, TVA et droits d’enregistrement – gratuit, sans inscription, aussi sur GSM.',
    'cnt_exams': 'épreuves corrigées',
    'mo_f1a': 'Salaire brut mensuel (€)', 'mo_f1a_v': 3500, 'mo_f1b': 'Année',
    'sec_cat_sd': 'Toutes les catégories pour la Belgique',
    'about': 'Des calculateurs fondés sur les règles et montants officiels en Belgique (SPF Emploi, SPF Finances, ONSS, Conseil national du travail, Service fédéral des Pensions et Régions). Le calcul se fait sur votre appareil, sans inscription.',
    'uses_default': ['Calculer vite sur GSM', 'Enregistrer et comparer plus tard'],
    'tab_ex': 'Exemples et guides',
    'step_sep': ', ',
    'faq': [
        ['Les calculateurs sont-ils gratuits ?', 'Oui. Tous les calculateurs sont gratuits et utilisables sans inscription.'],
        ['Mes données sont-elles envoyées quelque part ?', 'Non. Le calcul se fait directement dans votre navigateur.'],
        ['D’où viennent les règles et les montants ?', 'Des sources officielles citées sur chaque page – par exemple le SPF Emploi pour le préavis et les heures supplémentaires, l’ONSS pour le pécule de vacances, le Conseil national du travail pour le salaire minimum, le SPF Finances pour la TVA et les Régions pour les droits d’enregistrement.'],
        ['Le résultat remplace-t-il un conseil ?', 'Non. Les montants sont des estimations indicatives, pas un conseil fiscal, juridique ni financier. En cas de doute, vérifiez auprès de votre secrétariat social, de votre employeur ou de l’organisme concerné.'],
        ['Comment garder un calculateur ?', 'Touchez ☆ Favori. Il apparaîtra dans « Mes calculateurs favoris » sur cet appareil.'],
        ['J’ai trouvé une erreur. Comment la signaler ?', 'Par la page « Signaler une erreur » en bas de page. Nous corrigeons dès que possible.'],
    ],
    'share_text': 'Regarde ce calculateur :',
})
S['inst_pc'] = ['Dans Chrome ou Edge, cliquez sur l’icône d’installation dans la barre d’adresse',
                'Ou menu → Installer l’application',
                'Ouvrez-la ensuite depuis le menu Démarrer ou le Dock']
S['share_names'] = {'whatsapp': 'WhatsApp', 'facebook': 'Facebook', 'messenger': 'Messenger', 'linkedin': 'LinkedIn', 'x': 'X',
                    'telegram': 'Telegram', 'instagram': 'Instagram', 'email': 'E-mail', 'sms': 'SMS', 'fav': '☆ Favoris', 'copy': 'Copier le lien'}
S['news_tabs'] = {'news': 'Actus', 'dates': 'Dates', 'notices': 'Nouveautés'}
# 숫자 옆 낱말 단수·복수 ('1 calculateur' / '5 calculateurs') — 제목 낱말(cat_n)은 그대로 (최종 검토 6)
S['cat_n_forms'] = ['calculateur', 'calculateurs']
S['cnt_calcs_forms'] = ['calculateur', 'calculateurs']
D['s'] = S

# ------------------------------------------------------------------ 시험 글자 (플랑드르 의대·치대 입학시험 — 지금은 '준비 중')
E = copy.deepcopy(B['exam'])
for k in ('notes', 'names', 'orgs', 'part_strip_year', 'cad_lower'):
    E.pop(k, None)
EX_NAME = 'Examen d’entrée médecine et dentisterie (Flandre)'
E.update({
    'home_h1_html': 'Examens <b>questions officielles et corrigés</b>',
    'home_lead': 'Les questions et corrigés officiels des examens d’entrée en Belgique. Nous vérifions chaque épreuve par rapport à la source officielle : les épreuves marquées « en préparation » seront mises en ligne dès qu’elles auront été vérifiées.',
    'search_ph': 'Rechercher : examen d’entrée, médecine…',
    'rows': [['Examens d’entrée', 'group:vestibular,outro']],
    'subjects': [],
    'links': [],
    'result_link': '',
    'groups': {'vestibular': 'Examens d’entrée', 'outro': 'Examens d’entrée', 'licenca': 'Autres examens', 'servidor': 'Autres examens',
               'policia': 'Autres examens', 'militar': 'Autres examens', 'professor': 'Autres examens'},
    'tabs': ['Examens d’entrée', 'Tout'],
    'tabs_all': 'Tout',
    'names': {'toelatingsexamen-arts-tandarts': EX_NAME},
    'orgs': {'toelatingsexamen-arts-tandarts': 'Communauté flamande · AHOVOKS'},
    'about': 'Nous rassemblons les questions et corrigés officiels des examens d’entrée et les vérifions avant de les mettre en ligne. Quand une épreuve est prête, vous pouvez la faire en ligne avec le vrai temps imparti, sans inscription, et la corriger avec le corrigé officiel. Seul l’organisateur de l’examen délivre le résultat officiel.',
    't_home_title': '{cat} : questions officielles et corrigés | {site}',
    'ban_new': 'Nouveau : {exam} {year} à corriger',
    'chips_days': '{n} parties',
    'r_dec': ',',
    'r_score': 'Points',
    'r_whole': 'Épreuve complète',
    'r_attempt_note': 'Seules les {n} premières questions répondues sont comptées.',
    't_file_label_only': True,
    # 시험 이름이 모음으로 시작해도 문법이 맞게(관사 'le/du' 앞에 이름을 두지 않음)
    't_faq_score_q': '{ex} : comment la note est-elle calculée ?',
    't_faq_tri_q': '{ex} {y} : combien de bonnes réponses faut-il ?',
    't_years_q': '{ex} : quelles années sont disponibles ?',
    'list_desc': 'Questions officielles – {exam} ({org}) : cochez vos réponses et voyez tout de suite vos bonnes réponses.',
    'round_desc': 'Questions officielles et corrigé – {exam} {year} ({org}). Cochez vos réponses et voyez tout de suite vos bonnes réponses.',
    'round_lead': 'Questions officielles – {exam} {year} ({org}). Choisissez votre partie ; ▶ Corriger ouvre une nouvelle fenêtre avec la grille de réponses et la correction immédiate.',
    'how_h': 'Déroulement – {exam} {year}',
    'faq': [['D’où vient le corrigé ?', 'Du corrigé officiel publié par l’organisateur ({org}). Les questions neutralisées sont comptées comme justes.'],
            ['Puis-je corriger seulement une partie ?', 'Oui. Vous pouvez toucher « Terminer » à tout moment ; les questions non cochées comptent comme vides.'],
            ['Mon épreuve est différente. Est-ce que ça marche quand même ?', 'Choisissez votre épreuve dans la liste : chaque épreuve a son propre corrigé.'],
            ['Le résultat me dit-il si j’ai réussi ?', 'Non. Vous voyez le nombre de bonnes réponses. Seul l’organisateur de l’examen délivre le résultat officiel.']],
    'upcoming': [],
})
D['exam'] = E

out = os.path.join(HERE, 'be.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(json.dumps(D)))
