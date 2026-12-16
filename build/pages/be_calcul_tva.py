"""Belgique – Calcul TVA (HTVA ↔ TVAC), enrichi le 16 décembre 2026.
Exemples calculés avec la formule de ce calculateur : TVAC = HTVA × (1 + taux) ; HTVA = TVAC ÷ (1 + taux).
Calculateur vérifié : formule et taux (21 / 12 / 6 / 0 %) corrects au 16/12/2026. Aucune modification du calcul
(ids b, r, d conservés). Aucun autre fichier du site n'utilise ce calcul (grep « Montant HTVA » : seule cette page),
donc pas de patch d'étape 7.

Sources officielles consultées le 16/12/2026 :
- Conseil des ministres 13/02/2026 (news.belgium.be/fr/node/42960/pdf) : AR approuvé en 2e lecture, seulement deux
  changements : logements meublés + emplacements de camping 6 % → 12 % ; pesticides et produits phytopharmaceutiques
  12 % → 21 %. (Le projet du 23/12/2025, node/42538, contenait aussi plats à emporter 6→12, accès culture/sport 6→12,
  boissons non alcoolisées en restaurant 21→12 : ces points ne sont plus dans le texte approuvé.)
- Circulaire SPF Finances 2026/C/58 (29/04/2026), résumé sur blog.forumforthefuture.be : AR du 14/02/2026, MB 23/02/2026,
  12 % pour la TVA exigible à partir du 01/03/2026 ; transition 6 % si réservation ≤ 28/02/2026 et TVA exigible ≤ 30/06/2026 ;
  petit-déjeuner 12 % ; minibar boissons 21 %.
- Conseil des ministres 13/11/2009 (news.belgium.be/fr/node/8625/pdf) : restaurant et restauration 12 % à l'exclusion des boissons.
- Circulaire 2023/C/64 (26/06/2023) : électricité, gaz naturel (usage non professionnel), chaleur (personnes physiques,
  contrat résidentiel) : 6 % permanent depuis 01/07/2023.
- Circulaire 2026/C/19 (20/01/2026), AR 18/12/2025 (MB 31/12/2025) : pompes à chaleur 6 % du 01/01/2026 au 31/12/2030,
  logement de moins de 10 ans, usage privé, consommateur final ; pompes hybrides exclues.
- Wallonie.be « taux réduit de TVA pour les travaux de rénovation » (mis à jour 02/12/2026) : 6 % si habitation ≥ 10 ans,
  usage (principalement) privé, facturé directement ; certains travaux restent à 21 %.
- Loi-programme du 18/07/2025 (MB 29/07/2025) + circulaire 2025/C/47 : partie spécifique des installations de chauffage
  central aux combustibles fossiles à 21 % ; réparation/entretien reste à 6 %. (Page SPF Finances bloquée par anti-robot ;
  contenu lu via un résumé qui cite la circulaire – à garder court.)
- Franchise des petites entreprises : 25 000 € HTVA (art. 56bis CTVA, loi du 10/02/2026), prorata en jours la 1re année
  (exemple officiel repris : 18 836 € pour un début au 01/04/2026), dépassement ≤ 10 % → reste l'année en cours ;
  > 10 % → régime normal dès l'opération qui fait dépasser. Amendement Chambre 56K1205/005 pour relever le seuil :
  simple proposition, non retenue dans le seuil appliqué.
- E-facturation : news.belgium.be node/39724 (10/04/2025, SPF Finances + SPF Economie) : obligatoire B2B entre assujettis
  belges au 01/01/2026, via Peppol ; node/43212 (10/03/2026) : 995 819 entreprises sur Peppol (≈ 83 %) ;
  forumforthefuture « fin de la période de tolérance » : tolérance générale 3 premiers mois 2026 terminée ;
  autofacturation jusqu'au 30/06/2026 ; entreprises en franchise en principe aussi concernées (au moins pour recevoir).
Laissé de côté (non vérifiable aujourd'hui, pages SPF Finances bloquées) : échéances de dépôt/paiement des déclarations
périodiques (chaîne TVA reportée, circ. 2025/C/62), seuil trimestriel/mensuel, montants des amendes e-facturation,
liste détaillée des biens à 6 % (alimentation, livres, médicaments…), taux 0 % (journaux), régime forfaitaire,
débat budgétaire d'octobre 2026 sur une refonte 22 % / 9 % (non décidé).
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/be/calcul-tva.html'
CHK = '16 décembre 2026'
RATES = [(.21, '21 %'), (.12, '12 %'), (.06, '6 %')]


def e(x, d=2):
    s = f"{x:,.{d}f}".replace(',', ' ').replace('.', ',')
    return s + ' €'


def pct(x, d=2):
    return f"{x * 100:.{d}f}".replace('.', ',') + ' %'


def calc(b, r, gross):
    net = b / (1 + r) if gross else b
    gr = b if gross else b * (1 + r)
    return net, gr - net, gr


# Tableau 1 : 100 € à chaque taux
t1 = []
for r, n in RATES:
    _, u1, g1 = calc(100, r, False)
    n2, u2, _ = calc(100, r, True)
    t1.append([n, e(g1), e(u1), e(n2), e(u2), pct(r / (1 + r))])

# Tableau 2 : montants TVAC courants
AM = [10, 50, 121, 250, 500, 1000, 5000]
t2 = []
for a in AM:
    row = [e(a, 0)]
    for r, _ in RATES:
        n, u, g = calc(a, r, True)
        row.append(f"{e(n)} + {e(u)}")
    t2.append(row)

# Exemples
GR = calc(2500, .21, False)          # graphiste indépendante
HO = calc(240, .12, True)            # hôtel 2 nuits
HO6 = HO[0] * 1.06                   # même HTVA à 6 %
RP = calc(64, .12, True)             # plats au restaurant
RB = calc(18, .21, True)             # boissons
RN6 = calc(8000, .06, False)         # rénovation salle de bain
RN21 = calc(8000, .21, False)
CH21 = calc(4500, .21, False)        # chaudière gaz remplacée
CH6 = calc(4500, .06, False)
EL = calc(95, .06, True)             # facture électricité
PAC6 = calc(12000, .06, False)       # pompe à chaleur
PAC21 = calc(12000, .21, False)
assert round(GR[2], 2) == 3025 and round(HO[1], 2) == 25.71

ex_rows = [
    ['Facture d’une graphiste indépendante', '21 %', '2 500,00 € HTVA', e(GR[0]), e(GR[1]), e(GR[2])],
    ['Deux nuits d’hôtel à Bruges', '12 %', '240,00 € TVAC', e(HO[0]), e(HO[1]), e(HO[2])],
    ['Plats au restaurant (sans les boissons)', '12 %', '64,00 € TVAC', e(RP[0]), e(RP[1]), e(RP[2])],
    ['Boissons du même repas', '21 %', '18,00 € TVAC', e(RB[0]), e(RB[1]), e(RB[2])],
    ['Rénovation d’une salle de bain (maison de 1985)', '6 %', '8 000,00 € HTVA', e(RN6[0]), e(RN6[1]), e(RN6[2])],
    ['Remplacement d’une chaudière au gaz', '21 %', '4 500,00 € HTVA', e(CH21[0]), e(CH21[1]), e(CH21[2])],
    ['Facture mensuelle d’électricité d’un ménage', '6 %', '95,00 € TVAC', e(EL[0]), e(EL[1]), e(EL[2])],
    ['Pompe à chaleur dans une maison de 2020', '6 %', '12 000,00 € HTVA', e(PAC6[0]), e(PAC6[1]), e(PAC6[2])],
]

# Franchise : prorata la première année
FR_APR = 25000 * 275 / 365       # début au 1er avril 2026
FR_SEP = 25000 * 122 / 365       # début au 1er septembre 2026
assert round(FR_APR) == 18836

FAQ = [
    ('Comment calculer la TVA à 21 % sur un montant HTVA ?',
     f'Multipliez par 1,21. 100 € HTVA donnent 121 € TVAC, dont 21 € de TVA. Pour une facture de 2 500 € HTVA, le client paie {e(GR[2])}.'),
    ('Comment retirer la TVA d’un prix TVAC ?',
     f'Divisez par 1,21 (ou 1,12, ou 1,06 selon le taux). 121 € TVAC donnent 100 € HTVA. Ne retirez pas 21 % du prix : vous obtiendriez 95,59 € au lieu de 100 €. Dans un prix TVAC à 21 %, la TVA représente {pct(.21 / 1.21)} du total.'),
    ('Combien de TVA dans 100 € TVAC ?',
     f'À 21 % : {e(calc(100, .21, True)[1])}. À 12 % : {e(calc(100, .12, True)[1])}. À 6 % : {e(calc(100, .06, True)[1])}.'),
    ('Quel est le taux de TVA d’une nuit d’hôtel en Belgique en 2026 ?',
     '12 % depuis le 1er mars 2026, au lieu de 6 % avant. Le petit-déjeuner servi sur place suit le même taux de 12 %. Les réservations faites au plus tard le 28 février 2026 pouvaient garder 6 % si la TVA devenait exigible au plus tard le 30 juin 2026.'),
    ('Les plats à emporter sont-ils passés à 12 % ?',
     'Non. Le projet de décembre 2025 prévoyait de passer certains repas à emporter, l’accès aux activités culturelles et sportives et les boissons non alcoolisées au restaurant à 12 %. Le texte approuvé le 13 février 2026 ne garde que deux changements : hébergement et camping à 12 %, pesticides à 21 %.'),
    ('Quelle TVA au restaurant ?',
     'Le service de restaurant est à 12 %, mais pas les boissons, qui restent au taux normal de 21 %. Sur une addition, le restaurateur sépare donc les deux montants.'),
    ('Quand ai-je droit à 6 % de TVA pour des travaux ?',
     'Pour une rénovation, l’habitation doit avoir au moins 10 ans, servir (principalement) de logement privé, et les travaux doivent vous être facturés directement. Certains travaux restent à 21 %, notamment la partie spécifique d’une chaudière au gaz ou au mazout depuis le 29 juillet 2025.'),
    ('Quel est le seuil de la franchise TVA en 2026 ?',
     f'25 000 € de chiffre d’affaires annuel hors TVA. Si vous démarrez en cours d’année, le seuil est réduit au prorata des jours : environ {e(FR_APR, 0)} pour un début au 1er avril 2026.'),
    ('Une petite entreprise en franchise doit-elle utiliser Peppol ?',
     'En principe oui, au moins pour recevoir des factures électroniques de ses fournisseurs belges. La facturation électronique structurée est obligatoire entre assujettis belges depuis le 1er janvier 2026. Une entreprise qui n’a aucun échange de factures avec des assujettis belges n’est pas visée.'),
    ('Une facture en PDF par e-mail suffit-elle encore ?',
     'Plus entre entreprises belges assujetties : depuis le 1er janvier 2026, la facture doit être un fichier structuré envoyé via le réseau Peppol. La tolérance des trois premiers mois de 2026 est terminée. Pour un client particulier, l’obligation ne s’applique pas.'),
    ('Que signifient HTVA, TVAC et TVA comprise ?',
     'HTVA veut dire hors TVA : le prix avant taxe. TVAC veut dire TVA comprise : le prix que paie le consommateur. La différence entre les deux est le montant de TVA.'),
]

t1h = ['Taux', '100 € HTVA → TVAC', 'dont TVA', '100 € TVAC → HTVA', 'TVA incluse', 'Part de TVA dans un prix TVAC']
t2h = ['Prix TVAC', 'à 21 %', 'à 12 %', 'à 6 %']

art = f'''
<p>Pour passer de HTVA à TVAC au taux normal belge, on multiplie par 1,21. Pour faire l’inverse, on divise par 1,21. Les deux taux réduits fonctionnent pareil avec 1,12 et 1,06. Le calculateur ci-dessus fait les deux sens ; il suffit de choisir si votre montant est hors TVA ou TVA comprise.</p>

<h2 id="tableau">100 € à chaque taux</h2>
<p>Le même montant donne des résultats différents selon le sens du calcul. La dernière colonne est celle qu’on oublie le plus souvent : c’est la part de la TVA dans un prix qui la contient déjà.</p>
{table(t1h, t1)}
<p>Regardez la première ligne. 21 € de TVA sur 121 €, cela fait 17,36 % du prix, pas 21 %. C’est pour cela qu’on divise au lieu de soustraire. Si vous retirez 21 % de 121 €, vous tombez sur 95,59 €, et votre comptabilité est fausse de 4,41 €.</p>

<h2 id="montants">Montants courants décomposés</h2>
<p>Ce tableau part d’un prix TVAC, comme sur un ticket de caisse ou une facture de particulier. Dans chaque case, le premier montant est le prix HTVA et le second la TVA qu’il contient.</p>
{table(t2h, t2)}

<h2 id="taux">Quel taux pour quoi en 2026</h2>
<p>La Belgique a un taux normal et deux taux réduits. Les règles se trouvent dans le Code de la TVA et dans l’arrêté royal n° 20, qui liste les biens et services à taux réduit. Si une opération n’est pas dans cette liste, c’est 21 %.</p>
<p><b>21 %</b> est le taux par défaut. On le retrouve sur la plupart des services d’indépendants, l’électronique, les vêtements, les boissons servies au restaurant, les boissons du minibar à l’hôtel. Depuis le 1er mars 2026, les pesticides et produits phytopharmaceutiques y sont aussi (ils étaient à 12 %). Et depuis le 29 juillet 2025, la fourniture avec pose de la partie spécifique d’un chauffage central au gaz ou au mazout (chaudière, brûleur, régulation) est à 21 %, même dans une vieille maison.</p>
<p><b>12 %</b> s’applique aux services de restaurant et de restauration, sans les boissons. Depuis le 1er mars 2026, il vise aussi l’hébergement : hôtels, motels, chambres d’hôtes, une partie des locations de type Airbnb avec services, et les emplacements de camping. Avant cette date, c’était 6 %.</p>
<p><b>6 %</b> concerne notamment l’électricité et le gaz naturel des ménages (taux permanent depuis le 1er juillet 2023), la rénovation d’un logement d’au moins 10 ans, les pompes à chaleur installées entre le 1er janvier 2026 et le 31 décembre 2030 dans un logement de moins de 10 ans, et les repas à emporter.</p>
<p><b>0 % ou exonéré</b> : dans le calculateur, ce choix donne simplement HTVA = TVAC. C’est utile pour une entreprise en franchise, ou pour une activité exonérée par l’article 44 du Code de la TVA, qui ne facture pas de TVA du tout.</p>

<h2 id="mars2026">Ce qui a changé le 1er mars 2026</h2>
<p>Le gouvernement avait approuvé fin décembre 2025 un projet assez large : plats à emporter à 12 %, accès aux activités culturelles, sportives et de loisirs à 12 %, mais boissons non alcoolisées au restaurant baissées de 21 % à 12 %. Après l’avis du Conseil d’État, le texte final, approuvé le 13 février 2026, n’a gardé que deux mesures. L’arrêté royal date du 14 février 2026 et est paru au Moniteur belge le 23 février 2026.</p>
{table(['Opération', 'Avant le 1er mars 2026', 'Depuis le 1er mars 2026'], [
    ['Hôtel, chambre d’hôtes, logement meublé avec services', '6 %', '<b>12 %</b>'],
    ['Emplacement de camping (tente, caravane)', '6 %', '<b>12 %</b>'],
    ['Petit-déjeuner servi à l’hôtel', '6 %', '12 %'],
    ['Pesticides, produits phytopharmaceutiques', '12 %', '<b>21 %</b>'],
    ['Repas à emporter', '6 %', '6 % (projet abandonné)'],
    ['Entrée au musée, au cinéma, au club de sport', 'inchangé', 'inchangé (projet abandonné)'],
])}
<p>Pour les hôtels, il existe une mesure de transition. Une nuit réservée au plus tard le 28 février 2026 reste à 6 %, à condition que la TVA devienne exigible au plus tard le 30 juin 2026. Si le solde est payé plus tard, ce solde passe à 12 %. Concrètement, la plupart de ces séjours sont maintenant terminés : pour une réservation faite aujourd’hui, c’est 12 %.</p>
<p>Ce qui ne change pas : la location d’un logement pour plus de trois mois, ou sans services de type hôtelier, reste en principe exonérée. Un chalet ou un bungalow loué dans un camping suit souvent cette règle d’exonération immobilière. La taxe de séjour communale n’est pas touchée.</p>

<h2 id="exemples">Huit factures calculées</h2>
<div id="ex-table">{table(['Cas', 'Taux', 'Montant de départ', 'HTVA', 'TVA', 'TVAC'], ex_rows)}</div>
<h3>Une indépendante facture une entreprise</h3>
<p>Une graphiste de Liège facture un logo à 2 500 € HTVA. Elle ajoute 21 % : la facture monte à <b>{e(GR[2])}</b>. Les {e(GR[1])} ne sont pas à elle. Elle les reverse au SPF Finances avec sa déclaration périodique, après avoir déduit la TVA payée sur ses propres achats professionnels (ordinateur, logiciel). Son client assujetti, lui, récupère ces 525 € comme TVA déductible. Pour lui, seul le montant HTVA compte vraiment.</p>
<h3>Deux nuits d’hôtel : la hausse en euros</h3>
<p>Un couple paie 240 € TVAC pour deux nuits à Bruges. À 12 %, la TVA vaut {e(HO[1])} et le prix HTVA {e(HO[0])}. Avec le même prix HTVA à l’ancien taux de 6 %, le séjour aurait coûté {e(HO6)}. La hausse du taux représente donc environ <b>{e(HO[2] - HO6)}</b> sur ce séjour, si l’hôtel la répercute entièrement.</p>
<h3>Une addition au restaurant</h3>
<p>Pour un repas à deux à 82 € TVAC, le restaurateur doit séparer les plats et les boissons. 64 € de plats à 12 % contiennent {e(RP[1])} de TVA. 18 € de boissons à 21 % en contiennent {e(RB[1])}. Total : {e(RP[1] + RB[1])} de TVA. Avec le calculateur, faites deux calculs, un par taux. Un seul taux moyen donnerait un mauvais résultat.</p>
<h3>Une salle de bain refaite</h3>
<p>Dans une maison de 1985 habitée par ses propriétaires, un entrepreneur rénove la salle de bain pour 8 000 € HTVA. À 6 %, la facture est de {e(RN6[2])}. Si la maison avait moins de 10 ans, ce serait 21 %, soit {e(RN21[2])}. Écart : <b>{e(RN21[2] - RN6[2], 0)}</b>. Vérifiez l’âge du logement avant de signer : il se compte à partir de la première occupation.</p>
<h3>La chaudière au gaz : piège depuis 2025</h3>
<p>Remplacer une vieille chaudière au gaz par une neuve pour 4 500 € HTVA coûtait {e(CH6[2])} à 6 % avant le 29 juillet 2025. Aujourd’hui, la partie spécifique de l’installation est à 21 % : {e(CH21[2])}, soit {e(CH21[2] - CH6[2], 0)} de plus. Les radiateurs, les tuyaux et l’entretien de la chaudière restent à 6 % dans une maison de plus de 10 ans. Sur un devis, ces postes doivent donc apparaître sur des lignes séparées.</p>
<h3>Électricité et pompe à chaleur</h3>
<p>Une facture d’électricité de 95 € TVAC pour un ménage contient {e(EL[1])} de TVA à 6 %. Pour une pompe à chaleur de 12 000 € HTVA dans une maison construite en 2020, le taux réduit de 6 % s’applique jusqu’à fin 2030 : {e(PAC6[2])} au lieu de {e(PAC21[2])} à 21 %. Les pompes à chaleur hybrides en sont exclues.</p>

<h2 id="franchise">Franchise TVA : quand on ne facture pas de TVA</h2>
<p>Une petite entreprise dont le chiffre d’affaires annuel ne dépasse pas <b>25 000 € HTVA</b> peut demander la franchise de taxe. Elle ne facture alors pas de TVA à ses clients, mais elle ne récupère pas non plus la TVA payée sur ses achats. Elle reste connue de l’administration et dépose chaque année la liste de ses clients assujettis (pour 2025, exceptionnellement jusqu’au 30 avril 2026).</p>
<p>Si l’activité commence en cours d’année, le seuil est calculé au prorata des jours restants. Pour un début le 1er avril 2026, il reste 275 jours sur 365 : 25 000 × 275 ÷ 365 = environ <b>{e(FR_APR, 0)}</b>. Pour un début le 1er septembre 2026, avec 122 jours, le seuil tombe à environ {e(FR_SEP, 0)}.</p>
<p>Et si on dépasse ? Prenons un photographe en franchise qui atteint 26 800 € en 2026. C’est au-dessus de 25 000 €, mais de moins de 10 % (la limite est 27 500 €). Il reste en franchise pour 2026, puis passe au régime normal. S’il avait dépassé 27 500 €, il aurait dû facturer la TVA dès l’opération qui fait franchir ce montant, sans effet rétroactif sur les factures précédentes.</p>
<p>Est-ce que la franchise vaut le coup ? Pour quelqu’un qui travaille surtout pour des particuliers, oui, presque toujours : ses prix restent 21 % moins chers. Pour quelqu’un qui travaille pour des entreprises et achète beaucoup de matériel, c’est souvent l’inverse, parce que ses clients récupèrent de toute façon la TVA et lui pourrait déduire celle de ses achats.</p>
<p>Dans le calculateur, une entreprise en franchise choisit « 0 % / exonéré » : le montant facturé est le même avec ou sans TVA. Son client particulier paie donc le prix affiché, sans supplément.</p>

<h2 id="peppol">Facture électronique et Peppol depuis 2026</h2>
<p>Depuis le 1er janvier 2026, les entreprises belges assujetties à la TVA doivent s’échanger des factures électroniques structurées. Un PDF envoyé par e-mail ne suffit plus entre elles. La facture passe par le réseau Peppol, d’un logiciel de facturation à un autre. Le SPF Finances a accordé une tolérance pendant les trois premiers mois de 2026 ; elle est terminée. Pour l’autofacturation, une tolérance plus courte courait jusqu’au 30 juin 2026.</p>
<p>Début mars 2026, le SPF Finances comptait 995 819 entreprises inscrites sur Peppol, environ 83 % de celles qui sont visées. Les entreprises en franchise sont en principe concernées aussi : même si elles ne facturent que des particuliers, elles doivent pouvoir recevoir les factures électroniques de leurs fournisseurs belges. Le site officiel efacture.belgium.be explique comment s’inscrire via son logiciel.</p>
<p>Pour vous, cela ne change pas le calcul : HTVA, taux et TVAC restent les mêmes. Ce qui change, c’est que le logiciel recalcule la TVA ligne par ligne. Si vos arrondis diffèrent de quelques centimes de ceux du calculateur, c’est souvent parce que le logiciel arrondit chaque ligne puis additionne.</p>

<h2 id="calcul">Le calcul, pas à pas</h2>
<p>Pour aller de HTVA vers TVAC, on applique la formule : TVAC = HTVA × (1 + taux). Avec 350 € HTVA à 21 % : 350 × 1,21 = 423,50 €. La TVA est la différence, 73,50 €.</p>
<p>Pour aller de TVAC vers HTVA, on divise : HTVA = TVAC ÷ (1 + taux). Avec 423,50 € TVAC à 21 % : 423,50 ÷ 1,21 = 350 €. Si vous voulez directement la TVA contenue, multipliez le prix TVAC par 21 ÷ 121 (soit 0,1736), ou par 12 ÷ 112 à 12 %, ou par 6 ÷ 106 à 6 %.</p>
<p>Un petit truc pour vérifier : le résultat HTVA doit toujours être plus petit que le TVAC, et la TVA doit être plus petite que le pourcentage du taux appliqué au prix TVAC. Si ce n’est pas le cas, vous avez soustrait au lieu de diviser.</p>

<h2 id="erreurs">Erreurs fréquentes</h2>
<ul>
<li><b>Soustraire 21 % au lieu de diviser par 1,21.</b> Sur 1 000 € TVAC, la soustraction donne 790 € au lieu de {e(calc(1000, .21, True)[0])}.</li>
<li><b>Un seul taux pour un ticket mixte.</b> Au restaurant, à l’hôtel avec minibar, ou pour un chantier avec chaudière et radiateurs, plusieurs taux coexistent.</li>
<li><b>Appliquer 6 % à une maison récente.</b> Pour la rénovation, il faut 10 ans. Les pompes à chaleur sont l’exception inverse, réservée aux logements de moins de 10 ans.</li>
<li><b>Garder l’ancien taux d’hôtel.</b> Sur un devis ou un site de réservation encore à 6 %, vérifiez la date : depuis mars 2026, c’est 12 %.</li>
</ul>

<h2 id="faq" style="margin-top:22px">Questions fréquentes</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (consultées le {CHK}) : <a href="https://news.belgium.be/fr/node/42960/pdf" rel="nofollow">Conseil des ministres du 13/02/2026 – réforme de certains taux de TVA</a> ; <a href="https://news.belgium.be/fr/node/42538/pdf" rel="nofollow">Conseil des ministres du 23/12/2025 – projet initial</a> ; <a href="https://blog.forumforthefuture.be/fr/article/circulaire-2026c58-relative-au-taux-reduit-de-tva-applicable-a-la-fourniture-de-logements-meubles-et-a-la-mise-a-disposition-demplacements-pour-le-camping/31152" rel="nofollow">Circulaire SPF Finances 2026/C/58 (logements meublés, camping)</a> ; <a href="https://news.belgium.be/fr/node/8625/pdf" rel="nofollow">Restaurant et restauration à 12 %, hors boissons</a> ; <a href="https://www.uvcw.be/no_index/files/11242-circ-2023-c-64---tva---%C3%A9nergie.pdf" rel="nofollow">Circulaire 2023/C/64 (électricité, gaz à 6 %)</a> ; <a href="https://blog.oeccbb.be/fr/article/circulaire-2026c19-relative-a-la-reintroduction-du-taux-reduit-de-tva-applicable-a-la-livraison-avec-installation-de-pompes-a-chaleur/29973" rel="nofollow">Circulaire 2026/C/19 (pompes à chaleur)</a> ; <a href="https://fin.belgium.be/fr/particuliers/habitation/construire-renover/renover/modification-taux-tva-installations-combustibles" rel="nofollow">SPF Finances – chauffage aux combustibles fossiles (loi-programme du 18/07/2025, circ. 2025/C/47)</a> ; <a href="https://www.wallonie.be/fr/demarches/beneficier-dun-taux-reduit-de-tva-pour-les-travaux-de-renovation-de-ma-maison" rel="nofollow">Wallonie – taux réduit pour la rénovation</a> ; <a href="https://blog.forumforthefuture.be/fr/article/franchise-tva-pour-petites-entreprises-ce-qui-change-en-2026/30813" rel="nofollow">Franchise TVA (art. 56bis CTVA, loi du 10/02/2026)</a> ; <a href="https://news.belgium.be/fr/node/39724/pdf" rel="nofollow">SPF Finances et SPF Economie – e-facturation au 1/1/2026</a> ; <a href="https://news.belgium.be/fr/node/43212/pdf" rel="nofollow">SPF Finances – entreprises inscrites sur Peppol</a> ; <a href="https://blog.forumforthefuture.be/fr/article/fin-de-la-periode-de-tolerance-pour-le-facturation/30802" rel="nofollow">Fin de la période de tolérance e-facturation</a> ; <a href="https://efacture.belgium.be/sites/default/files/guide-etape-par-etape.pdf" rel="nofollow">efacture.belgium.be – guide</a>. Les exemples sont calculés avec la formule de ce calculateur. Information générale, pas un conseil fiscal : en cas de doute sur le taux, demandez au SPF Finances ou à votre comptable.</p>'''

out = build(P, 'Calcul TVA Belgique 2026 – HTVA ↔ TVAC à 21 %, 12 % et 6 %',
            'TVA belge 2026 : 100 € HTVA = 121 € TVAC. Hôtels à 12 % depuis le 1er mars 2026, rénovation à 6 %, franchise 25 000 €, Peppol. Exemples chiffrés.',
            art, FAQ)
add_top(out, [('Par', 'Hong Life Calculators'), ('Vérifié le', CHK), ('Sources', 'SPF Finances, Conseil des ministres, Code TVA')],
        [('form', 'Calculateur'), ('tableau', '100 € à chaque taux'), ('montants', 'Montants courants'), ('taux', 'Quel taux pour quoi'),
         ('mars2026', 'Changements du 1er mars 2026'), ('exemples', 'Huit factures calculées'), ('franchise', 'Franchise TVA'),
         ('peppol', 'Facture électronique (Peppol)'), ('calcul', 'Le calcul pas à pas'), ('erreurs', 'Erreurs fréquentes'),
         ('faq', 'Questions fréquentes')],
        'Sur cette page', views=('#ex-table', 'fr'))
print(out)
print(GR, HO, HO6, RP, RB, RN6, RN21, CH6, CH21, EL, PAC6, PAC21, FR_APR, FR_SEP)
