import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, faq_html, add_top
P='/fr/credit-impot-garde-enfant.html'
CHK='3 décembre 2026'

form='''<form class="card" id="form" onsubmit="return false"><h2>Vos données</h2><label class="f"><span>Frais de garde payés dans l’année (€)</span><input id="f" inputmode="decimal" value="4000"><small>Montant après déduction du CMG (aide de la CAF) et des aides de l’employeur, sans les frais de repas.</small></label><label class="f"><span>Enfants de moins de 6 ans gardés hors du domicile</span><input id="k" inputmode="decimal" value="1"><small>Pour les frais de 2026 : enfants nés à partir du 1er janvier 2020.</small></label><label class="f"><span>Résidence de l’enfant</span><select id="alt"><option value="0" selected>Chez moi (à titre principal ou exclusif)</option><option value="1">Garde alternée (résidence partagée)</option></select></label></form>'''

calc='''function calc(){const k=Math.max(0,Math.round(num('k'))),f=Math.max(0,num('f')),alt=$('alt').value==='1',pl=alt?1750:3500;
 if(!k)return big('Crédit d’impôt','0 €','Il faut au moins un enfant de moins de 6 ans');
 const cap=pl*k,b=Math.min(f,cap),c=b*.5;
 return big('Crédit d’impôt',eur(c,0),'50 % de '+eur(b,0)+' de frais retenus')+kv([['Plafond de frais',eur(pl,0)+' × '+k+' = '+eur(cap,0)],['Crédit maximum',eur(cap/2,0)],['Frais non pris en compte',eur(Math.max(0,f-cap),0)],['Versé même si vous ne payez pas d’impôt','oui','t']])+'<p class="note">'+(alt?'Garde alternée : le plafond est divisé par deux pour chaque parent. ':'')+'Cases 7GA à 7GC (7GE à 7GG en garde alternée) de la déclaration 2042-RICI.</p>'}'''

eur=lambda x:f"{round(x):,} €".replace(',',' ')
def cr(f,k,alt=False):
    pl=1750 if alt else 3500
    return min(f,pl*k)*.5
ex=[('Crèche, 1 enfant',2000,1,False),('Assistante maternelle, 1 enfant',4000,1,False),('2 enfants en crèche',8000,2,False),('2 enfants, 5 000 € de frais',5000,2,False),('Garde alternée, 1 enfant',3000,1,True)]
rows=[[a,eur(f),str(k),eur(min(f,(1750 if t else 3500)*k)),'<b>'+eur(cr(f,k,t))+'</b>'] for a,f,k,t in ex]
print(rows)

fig=[['Taux du crédit','50 %','La moitié des frais retenus vous est rendue.'],
     ['Plafond de frais','3 500 € par enfant','Donc 1 750 € de crédit au maximum par enfant et par an.'],
     ['Garde alternée','1 750 € de frais par parent','Le crédit est au maximum de 875 € par enfant pour chaque parent.'],
     ['Âge de l’enfant','moins de 6 ans au 1er janvier','Frais 2025 : nés à partir du 1/1/2019. Frais 2026 : nés à partir du 1/1/2020.'],
     ['À déduire des frais','CMG, aides de l’employeur','Les frais de nourriture (repas) ne comptent pas non plus.'],
     ['Avance en janvier','60 %','Si vous aviez ce crédit l’an dernier, 60 % sont versés mi-janvier. Le reste est calculé avec votre déclaration.'],
     ['Où le déclarer','cases 7GA, 7GB, 7GC','Formulaire 2042-RICI. En garde alternée : 7GE, 7GF, 7GG.']]

FAQ=[
("Quel est le montant du crédit d’impôt pour frais de garde en 2026 ?","Il est égal à 50 % des frais de garde, dans la limite de 3 500 € de frais par enfant de moins de 6 ans. Le crédit maximum est donc de <b>1 750 € par enfant</b> et par an. Les règles n’ont pas changé pour les frais de 2026."),
("Combien je récupère pour 4 000 € de crèche ?","1 750 €. Les frais sont plafonnés à 3 500 €, et 50 % de 3 500 € = 1 750 €. Les 500 € au-dessus du plafond ne donnent rien."),
("Le CMG est-il déduit des frais de garde ?","Oui. Vous déclarez les frais réellement payés, moins le complément de libre choix du mode de garde (CMG) versé par la CAF ou la MSA, et moins les aides de l’employeur. Les frais de repas sont exclus."),
("Je ne paie pas d’impôt, est-ce que je touche le crédit ?","Oui. C’est un crédit d’impôt : si son montant dépasse votre impôt, la différence vous est remboursée."),
("Comment ça marche en garde alternée ?","Chaque parent déclare ses propres frais, avec un plafond de 1 750 € par enfant au lieu de 3 500 €. Le crédit maximum est donc de 875 € par enfant pour chaque parent (cases 7GE à 7GG)."),
("La nounou à domicile donne-t-elle droit à ce crédit ?","Non. La garde à domicile relève du crédit d’impôt pour l’emploi d’un salarié à domicile : 50 % des dépenses dans la limite de 12 000 €, majorée de 1 500 € par enfant à charge. Ce crédit-ci concerne la garde hors du domicile : crèche, halte-garderie, assistante maternelle agréée, garderie ou centre de loisirs."),
]

art=f'''<h2 id="figures">Les règles en 2026</h2>
'''+table(['Règle','Montant','Ce que ça veut dire'],fig)+f'''
<h2 id="ex">Exemples de calcul</h2>
<div id="examples">'''+table(['Situation','Frais nets payés','Enfants','Frais retenus','Crédit d’impôt'],rows)+f'''</div>
<ul><li><b>2 000 € de crèche</b> (sous le plafond) : vous récupérez la moitié, <b>1 000 €</b>.</li>
<li><b>4 000 € d’assistante maternelle</b> : seuls 3 500 € comptent, le crédit est de <b>1 750 €</b>.</li>
<li><b>Deux enfants, 5 000 € de frais</b> : le plafond est de 7 000 €, donc tout compte : <b>2 500 €</b>.</li></ul>
<p class="note">Calculs faits avec la formule de cette calculatrice. Les frais sont déjà nets du CMG et des repas.</p>
<h2 id="how">Comment ça se calcule</h2>
<p>Exemple : votre assistante maternelle vous a coûté 6 000 € dans l’année. La CAF vous a versé 2 500 € de CMG (exemple). Vos frais nets sont donc 6 000 − 2 500 = <b>3 500 €</b>. Le crédit vaut 50 % × 3 500 € = <b>1 750 €</b>.</p>
<ul><li><b>Frais retenus</b> = le plus petit entre vos frais nets et 3 500 € × nombre d’enfants.</li>
<li><b>Crédit</b> = frais retenus × 50 %.</li>
<li><b>CMG</b> (complément de libre choix du mode de garde) : aide de la CAF ou de la MSA pour payer une assistante maternelle ou une micro-crèche.</li>
<li><b>Crédit d’impôt</b> : somme retirée de votre impôt, et remboursée si elle est plus grande que l’impôt.</li></ul>
<h2 id="tips">Conseils et erreurs fréquentes</h2>
<ul><li><b>Ne pas oublier de retirer le CMG</b> : l’administration peut corriger votre déclaration.</li>
<li><b>Gardez l’attestation</b> de la crèche ou les bulletins de l’assistante maternelle : ils montrent les frais payés.</li>
<li><b>L’âge compte au 1er janvier</b> : un enfant qui a 6 ans en cours d’année ouvre encore droit au crédit pour cette année-là s’il avait moins de 6 ans au 1er janvier.</li>
<li><b>L’école ne compte pas</b>, sauf la garderie en dehors des heures de classe.</li></ul>
'''+faq_html(FAQ,'Questions fréquentes').replace('<h2 style="margin-top:22px">','<h2 id="faq" style="margin-top:22px">',1)+f'''
<p class="note">Sources (vérifiées le {CHK}) : <a href="https://www.legifrance.gouv.fr/codes/id/LEGISCTA000021507967" rel="nofollow">Code général des impôts, art. 200 quater B (version en vigueur depuis le 16 février 2025)</a> ; <a href="https://www.impots.gouv.fr/particulier/questions/je-fais-garder-mon-jeune-enfant-lexterieur-du-domicile-que-puis-je-deduire" rel="nofollow">impots.gouv.fr – Je fais garder mon jeune enfant à l’extérieur du domicile</a> ; <a href="https://www.impots.gouv.fr/www2/fichiers/documentation/brochure/ir_2026/pdf_som/13-RICI_2042_237a256.pdf" rel="nofollow">Brochure pratique impôt sur le revenu 2026 (réductions et crédits)</a> ; <a href="https://www.impots.gouv.fr/particulier/questions/jai-obtenu-des-reductions-et-credits-dimpot-suis-je-concerne-par-le-versement" rel="nofollow">impots.gouv.fr – Avance de 60 % en janvier</a>. Le résultat est une estimation.</p>'''

out=build(P,'Crédit d’impôt frais de garde 2026 : 50 %, jusqu’à 1 750 € par enfant',
 'Calculez votre crédit d’impôt pour frais de garde d’enfant de moins de 6 ans : 50 % des frais nets du CMG, plafond 3 500 € (1 750 € en garde alternée). Exemples 2026.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Par','Hong Life Calculators'),('Vérifié le',CHK),('Sources','Légifrance, impots.gouv.fr')],
 [('form','Calculatrice'),('figures','Règles 2026'),('ex','Exemples'),('how','Comment ça se calcule'),('tips','Conseils'),('faq','Questions fréquentes')],'Sur cette page',('#examples','fr'))
print(out)
