import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/be/calcul-remboursement-dette.html'
calc='''function calc(){const B=num('B'),i=Math.pow(1+num('a')/100,1/12)-1,p=num('p'),p24=B*i/(1-Math.pow(1+i,-24));if(p<=B*i)return big(O.mo,O.never,O.min+': '+mf(B*i+1))+kv([[O.p24,mf(p24)]]);
 let b=B,k=0,ti=0;while(b>0.005&&k<1200){const x=b*i;ti+=x;b=b+x-p;k++}
 return big(O.mo,nn(k,0),O.tint+': '+mf(ti))+kv([['Taux mensuel équivalent',(i*100).toLocaleString('fr-BE',{maximumFractionDigits:3})+' %'],[O.tint,mf(ti),'neg'],[O.tot,mf(B+ti)],[O.p24,mf(p24)]])}'''
def sim(B,a,p):
    i=(1+a/100)**(1/12)-1
    if p<=B*i: return None
    b=B;k=0;ti=0
    while b>0.005 and k<1200:
        x=b*i;ti+=x;b=b+x-p;k+=1
    return k,ti,B*i/(1-(1+i)**-24),i
def e(x,d=0):
    s=f"{x:,.{d}f}".replace(',',' ').replace('.',','); return s+' €'
CASES=[(4500,14,100),(4500,14,180),(4500,14,250),(2000,12,100),(1000,10,50)]
EX=[]
for B,a,p in CASES:
    k,ti,p24,i=sim(B,a,p); EX.append([e(B),f'{a} %',e(p),f'<b>{k} mois</b>',e(ti),e(B+ti)])
k180=sim(4500,14,180); k100=sim(4500,14,100); k250=sim(4500,14,250)
assert k180[0]==30 and k100[0]==63
FAQ=[
("En combien de temps vais-je rembourser 4 500 € à 14 % ?",f"Avec 180 € par mois : <b>30 mois</b> et environ {e(k180[1])} d’intérêts. Avec 100 € par mois : 63 mois et {e(k100[1])} d’intérêts. Avec 250 € : 21 mois et {e(k250[1])}."),
("Pourquoi ma dette ne baisse-t-elle presque pas ?",f"Parce que les intérêts du mois sont payés en premier. À 14 % de TAEG, 4 500 € coûtent environ {e(4500*k180[3],2)} d’intérêts le premier mois. Sur 100 € payés, il ne reste qu’environ {e(100-4500*k180[3],2)} pour réduire la dette."),
("Quelle mensualité pour être libéré en 2 ans ?",f"Pour 4 500 € à 14 % de TAEG, environ <b>{e(k180[2],2)}</b> par mois pendant 24 mois. Le calculateur l’affiche pour vos propres chiffres."),
("Qu’est-ce que le TAEG ?","Le taux annuel effectif global. Il compte les intérêts et les autres frais du crédit, comme les frais de dossier, sur une année. Le prêteur ne peut pas facturer de frais qui ne sont pas inclus dans le TAEG. Il existe des TAEG maximaux légaux, publiés par le SPF Economie."),
("Que se passe-t-il si je ne paie pas ?","Le prêteur signale le retard à la Centrale des Crédits aux Particuliers de la Banque nationale dans les 8 jours ouvrables. Un retard régularisé reste enregistré 1 an. S’il n’est jamais régularisé, il reste jusqu’à 10 ans. Cela peut bloquer un futur crédit."),
("Où trouver de l’aide si je n’arrive plus à rembourser ?","Un médiateur de dettes agréé peut négocier un plan avec vos créanciers : CPAS de votre commune, avocat, notaire ou ASBL agréée. Infos régionales : grepa.be (Bruxelles), observatoire-credit.be (Wallonie), vlaamscentrumschuldenlast.be (Flandre).")]
art='''<h2 id="ex">Exemples chiffrés</h2>
<div id="examples">'''+table(['Dette','TAEG','Mensualité','Durée','Intérêts payés','Total remboursé'],EX)+'''</div>
<p class="note">Calculé avec la formule de ce calculateur : le TAEG est converti en taux mensuel équivalent, intérêts calculés chaque mois sur le solde restant.</p>
<h2 id="how">Comment ça marche</h2>
<p><b>D’abord l’exemple :</b> Julie doit 4 500 € sur son ouverture de crédit, à 14 % de TAEG. Elle paie 180 € par mois.</p>
<ol><li>Taux mensuel : 14 % par an correspond à <b>1,098 %</b> par mois (et non 14 ÷ 12 = 1,167 %, car le TAEG inclut déjà l’effet des intérêts composés).</li>
<li>Mois 1 : intérêts = 4 500 × 1,098 % ≈ <b>49,41 €</b>. Il reste 180 − 49,41 = 130,59 € pour la dette.</li>
<li>Le mois suivant, la dette est plus petite, donc les intérêts aussi. Le calcul se répète jusqu’à zéro.</li>
<li>Résultat : <b>30 mois</b> et environ 790 € d’intérêts au total.</li></ol>
<p>Quelques mots expliqués :</p>
<ul><li><b>Ouverture de crédit</b> (crédit renouvelable) : une réserve d’argent, souvent liée à une carte, que vous pouvez réutiliser après avoir remboursé.</li>
<li><b>TAEG</b> : le coût total du crédit sur un an, intérêts et frais compris. C’est le bon chiffre pour comparer deux crédits.</li>
<li><b>Délai de zérotage</b> : pour une ouverture de crédit, le délai dans lequel le solde doit être remboursé entièrement au moins une fois. Pour un découvert sur compte, il faut dans la plupart des cas revenir à zéro au moins tous les trois mois.</li></ul>
<h3>Conseils et erreurs fréquentes</h3>
<ul><li><b>Payer seulement le minimum.</b> Avec 100 € au lieu de 180 € par mois, la dette de 4 500 € dure 63 mois et coûte plus du double d’intérêts.</li>
<li><b>Rembourser d’abord le crédit le plus cher.</b> Si vous avez plusieurs dettes, mettez l’argent en plus sur celle qui a le TAEG le plus élevé.</li>
<li><b>Regrouper vers un prêt à tempérament.</b> Un prêt avec une durée fixe a souvent un TAEG plus bas qu’une carte. Comparez le TAEG et le coût total, pas seulement la mensualité.</li>
<li><b>Réutiliser la réserve.</b> Si vous dépensez à nouveau sur la carte, la durée calculée ici ne tient plus.</li></ul>
<h2 id="faq" style="margin-top:22px">Questions fréquentes</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (consultées le 2 décembre 2026) : <a href="https://www.wikifin.be/fr/thematiques/emprunter/credits-la-consommation/taeg" rel="nofollow">Wikifin (FSMA) – Le TAEG</a> ; <a href="https://www.wikifin.be/fr/budget-payer-emprunter-et-assurer/pret-et-credit/les-differentes-sortes-de-prets-ou-credits-0" rel="nofollow">Wikifin – Les différentes sortes de crédits</a> ; <a href="https://www.wikifin.be/fr/budget-payer-emprunter-et-assurer/pret-et-credit/comment-rembourser-un-emprunt-ou-un-credit/que" rel="nofollow">Wikifin – Médiation de dettes</a> ; <a href="https://www.nbb.be/en/central-credit-registers/icr/about-icr" rel="nofollow">Banque nationale de Belgique – Centrale des Crédits aux Particuliers</a> ; <a href="https://legislation.gov.uk/eudr/2008/48/annex/I/2020-01-31" rel="nofollow">Directive 2008/48/CE, annexe I (calcul du TAEG)</a>. TAEG maximaux légaux : SPF Economie. Information générale, pas un conseil financier.</p>'''
out=build(P,'Calcul remboursement de dette – Durée et intérêts (TAEG)',
 'Combien de mois pour rembourser votre crédit renouvelable ou carte ? 4 500 € à 14 % de TAEG avec 180 €/mois : 30 mois. Exemples, intérêts, conseils.',
 art,FAQ,calc=calc)
add_top(out,[('Par','Hong Life Calculateurs'),('Vérifié','2/12/2026'),('Sources','Wikifin, BNB')],
 [('form','Calculateur'),('ex','Exemples'),('how','Comment ça marche'),('faq','Questions fréquentes')],'Sur cette page',('#examples','fr'))
print(out)
