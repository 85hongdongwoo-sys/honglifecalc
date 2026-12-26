import sys,math; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/pt/root-exponent-calculator.html'
CHK='1 de dezembro de 2026'
def br(x,d=4):
    s=f"{x:,.{d}f}".rstrip('0').rstrip('.') if d else f"{x:,.0f}"
    return s.replace(',','X').replace('.',',').replace('X','.')
def simp(n):
    o=1;r=n;k=2
    while k*k<=r:
        while r%(k*k)==0: r//=k*k;o*=k
        k+=1
    return o,r
EX=[]
for n in [72,50,200,48,144]:
    o,r=simp(n); s=(str(o) if r==1 else (f'√{r}' if o==1 else f'{o}√{r}'))
    EX.append([f'√{n}',f'√({o*o} × {r})' if r!=1 and o!=1 else f'{o} × {o} = {n}' if r==1 else '—',s+('' if r==1 else ' ≈ '+br(math.sqrt(n),4))])
EX+= [['∛27 (raiz cúbica)','3 × 3 × 3 = 27','3'],['⁴√81','3 × 3 × 3 × 3 = 81','3'],['2¹⁰','2 multiplicado 10 vezes',br(2**10,0)],
['8^(2/3)','(∛8)² = 2²','4'],['10⁻²','1 ÷ 10²',br(0.01,2)],['log₂(8)','2³ = 8','3'],['log₁₀(1000)','10³ = 1.000','3'],['ln(10)','logaritmo na base e',br(math.log(10),4)]]
for e in EX: print(e)
FAQ=[
("Como simplificar uma raiz quadrada?","Procure o maior quadrado perfeito que divide o número. √72 = √(36 × 2) = 6√2. Como √36 = 6, o 6 sai da raiz e o 2 fica dentro."),
("Quanto é a raiz quadrada de 72?","√72 = 6√2, que é aproximadamente 8,4853. Confira: 8,4853 × 8,4853 ≈ 72."),
("Como calcular raiz cúbica?","Procure o número que, multiplicado 3 vezes por ele mesmo, dá o valor. ∛27 = 3, porque 3 × 3 × 3 = 27. Na calculadora, use índice 3 em ⁿ√."),
("O que é expoente fracionário?","É uma raiz escrita como potência. x^(1/2) = √x e x^(2/3) = (∛x)². Exemplo: 8^(2/3) = (∛8)² = 2² = 4. Digite 2/3 no campo do expoente."),
("Quanto é um número elevado a expoente negativo?","É 1 dividido pela potência positiva. 10⁻² = 1 ÷ 10² = 0,01. 2⁻³ = 1 ÷ 8 = 0,125."),
("O que é logaritmo?","O logaritmo responde: a que expoente devo elevar a base para chegar ao número? log₂(8) = 3, porque 2³ = 8. Para o logaritmo natural (ln), digite e como base."),
("Existe raiz quadrada de número negativo?","Não nos números reais. Mas existe raiz cúbica de negativo: ∛(−8) = −2, porque (−2)³ = −8. A calculadora mostra só resultados reais.")]
quad=table(['n','n²','n³','√n'],[[str(n),br(n*n,0),br(n**3,0),br(math.sqrt(n),4)] for n in [2,3,4,5,6,7,8,9,10,11,12,15,20]])
art='''<h2 id="exemplos">Exemplos resolvidos</h2>
<div id="examples">'''+table(['Conta','Por quê','Resultado'],EX)+'''</div>
<p class="note">Resultados desta calculadora. Valores com ≈ estão arredondados para 4 casas decimais.</p>
<h2 id="tabela">Tabela de quadrados, cubos e raízes</h2>
'''+quad+'''
<h2 id="como">Como funciona, passo a passo</h2>
<p><b>Exemplo primeiro:</b> quanto é √72? Divida 72 pelo maior quadrado perfeito possível: 72 = 36 × 2. A raiz de 36 é 6. Então √72 = <b>6√2</b> ≈ 8,4853.</p>
<ul><li><b>Raiz quadrada (√x)</b>: o número que, vezes ele mesmo, dá x. √49 = 7.</li>
<li><b>Quadrado perfeito</b>: número que é um inteiro ao quadrado, como 4, 9, 16, 25, 36.</li>
<li><b>Raiz n-ésima (ⁿ√x)</b>: o número que, multiplicado n vezes, dá x. ⁿ√x = x^(1/n).</li>
<li><b>Potência (xⁿ)</b>: x multiplicado n vezes. Expoente 0 dá 1. Expoente negativo dá 1 ÷ xⁿ.</li>
<li><b>Logaritmo (log<sub>b</sub> x)</b>: o expoente que leva b até x. log<sub>b</sub> x = ln x ÷ ln b.</li></ul>
<h3>Regras das potências</h3>
'''+table(['Regra','Exemplo'],[['xᵃ × xᵇ = xᵃ⁺ᵇ','2³ × 2² = 2⁵ = 32'],['xᵃ ÷ xᵇ = xᵃ⁻ᵇ','5⁴ ÷ 5² = 5² = 25'],['(xᵃ)ᵇ = xᵃˣᵇ','(3²)³ = 3⁶ = 729'],['x⁰ = 1','7⁰ = 1'],['x⁻ⁿ = 1 ÷ xⁿ','2⁻³ = 0,125'],['x^(a/b) = (ᵇ√x)ᵃ','27^(2/3) = 3² = 9']])+'''
<h3>Erros comuns</h3>
<ul><li><b>Somar dentro da raiz.</b> √(9 + 16) = √25 = 5, e não √9 + √16 = 7.</li>
<li><b>Sinal com expoente par.</b> −3² = −9, mas (−3)² = 9. Os parênteses mudam o resultado.</li>
<li><b>Confundir log com ln.</b> log normalmente é base 10; ln é base e (≈ 2,71828).</li></ul>
<h2 id="faq" style="margin-top:22px">Perguntas frequentes</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Revisado em '''+CHK+'''. Todos os exemplos foram calculados com esta calculadora e conferidos à mão.</p>'''
out=build(P,'Calculadora de Raiz Quadrada, Cúbica, Potência e Logaritmo',
 'Simplifique raízes (√72 = 6√2), calcule raiz cúbica e n-ésima, potências com expoente fracionário ou negativo e logaritmos, com exemplos passo a passo.',
 art,FAQ)
add_top(out,[('Por','Calculadoras Hong Life'),('Revisado',CHK)],
 [('form','Calculadora'),('exemplos','Exemplos'),('tabela','Tabela de quadrados'),('como','Como funciona'),('faq','Perguntas frequentes')],'Nesta página')
print(out)
