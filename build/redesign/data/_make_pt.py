"""writes build/redesign/data/pt.json — Portugal (/pt/), português europeu (pt-PT), como as páginas /pt/ existentes.
2026-12-24. Corrigir aqui e voltar a correr: python3 build/redesign/data/_make_pt.py
No fim controla: sem coreano, sem formas do Brasil (você, celular, ônibus, tela, cadastro, baixar app, planilha, aposentadoria,
salário-família, vestibular, gabarito, R$…), sem espanhol, e que as chaves de texto são as mesmas do Chile (cl.json).
Páginas de /pt/ escritas em português do Brasil (lang="pt-BR": teste de QI, saju, IMC… — ligadas por hreflang pt-BR às outras línguas)
e o conversor de moedas em BRL/IOF ficam fora do novo design (exclude) e não entram nas categorias de Portugal."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
A = '/pt/'
NB = '\u00a0'

# ------------------------------------------------------------------ organismos oficiais (só páginas iniciais)
AT = ["Portal das Finanças", "https://www.portaldasfinancas.gov.pt/"]
SS = ["Segurança Social", "https://www.seg-social.pt/"]
BP = ["Banco de Portugal", "https://www.bportugal.pt/"]
INE = ["INE", "https://www.ine.pt/"]
GOV = ["gov.pt", "https://www.gov.pt/"]
DGE = ["DGE", "https://www.dge.mec.pt/"]
IAVE = ["IAVE", "https://iave.pt/"]
ORG = ["Organismos oficiais", [AT, SS, GOV]]
DADOS = ["Dados oficiais", [BP, INE]]

S = {
    "all": "Todas",
    "all_title": "Todas as categorias",
    "more": "Mais",
    "close": "Fechar",
    "home": "Início",
    "search_ph": "Pesquisar no site",
    "search_main_ph": "Ex.: salário líquido, IRS",
    "search_cat_ph": "Pesquisar: {ex}",
    "search_btn": "Pesquisar",
    "see_subcats": "Ver subcategorias",
    "no_result": "Não encontrámos nada nesta categoria.",
    "main_h1_html": "Contas de <em>Portugal</em> 2026",
    "main_lead": "Salário líquido, IRS, subsídio de Natal, crédito habitação e exames nacionais — grátis, sem registo e no telemóvel.",
    "cnt_calcs": "ferramentas",
    "cnt_calcs_forms": ["ferramenta", "ferramentas"],
    "cnt_exams": "provas com chave oficial",
    "cnt_year": "valores novos quando forem publicados",
    "mo_aria": "Como funciona",
    "mo_steps": ["Passo 1", "Passo 2", "Passo 3"],
    "mo_t1": "Introduza os seus valores.",
    "mo_f1a": "Salário bruto mensal (€)",
    "mo_f1a_v": 1450,
    "mo_f1b": "Ano",
    "mo_t2": "Veja o resultado de imediato.",
    "mo_f2": "Cada passo da conta à vista",
    "mo_t3": "Guarde, compare e instale a app.",
    "mo_f3a": "⤓ App da categoria",
    "mo_f3a_v": "Funciona sem internet",
    "mo_f3b": "☆ Favoritos",
    "mo_f3b_v": "Fica neste dispositivo",
    "sec_new": "Atualizadas recentemente",
    "sec_new_sd": "As últimas que revimos",
    "sec_top": "As mais usadas",
    "sec_top_sd": "Grátis e sem registo.",
    "sec_topic": "Por tema",
    "sec_topic_sd": "Escolha pelo que quer resolver",
    "sec_cat": "Por categoria",
    "sec_cat_sd": "Todas as categorias de Portugal",
    "sec_about": "Sobre a Hong Life Calculators",
    "about": "Ferramentas feitas com as regras e os valores oficiais de Portugal (Autoridade Tributária, Segurança Social, Banco de Portugal, INE e IAVE). A conta é feita no seu dispositivo e não pedimos registo.",
    "sec_share": "Guardar e partilhar",
    "share_lead": "Para voltar a usar, guarde nos favoritos ou envie a alguém.",
    "pick_tag": "Novo",
    "pick_btn": "Ver agora →",
    "use_now": "Usar agora →",
    "use_now_btn": "Usar agora",
    "app_btn": "⤓ Instalar app",
    "fav_btn": "☆ Guardar",
    "fav_on": "★ Guardada",
    "share_btn": "↗ Partilhar",
    "copied": "Ligação copiada",
    "insta_tip": "Ligação copiada: cole-a no Instagram (stories ou biografia).",
    "share_names": {
        "whatsapp": "WhatsApp", "facebook": "Facebook", "x": "X", "telegram": "Telegram",
        "instagram": "Instagram", "fav": "☆ Favoritos", "copy": "Copiar ligação"},
    "chips_card": ["Grátis", "Sem registo"],
    "chip_top": "A mais usada",
    "uses_default": ["Conta rápida no telemóvel", "Guarde e compare depois"],
    "sub_default": "Introduza os seus valores e veja o resultado de imediato.",
    "cat_n": "ferramentas",
    "cat_n_forms": ["ferramenta", "ferramentas"],
    "cat_title_n": "simuladores",
    "cat_year": "valores novos quando forem publicados",
    "cat_zero": "registo",
    "cat_steps": ["Introduza os seus valores", "Veja o resultado de imediato", "Instale a app da categoria e use-a sem internet"],
    "sub_type": "Tipo",
    "sub_ex": "Exemplos",
    "tab_all": "Todas",
    "tab_calc": "Simuladores",
    "tab_ex": "Exemplos",
    "sort_top": "Mais usadas",
    "sort_new": "Mais recentes",
    "sort_az": "A–Z",
    "saved_h": "⭐ As minhas ferramentas guardadas",
    "saved_empty": "Toque em ☆ Guardar em qualquer ferramenta e ela aparece aqui.",
    "saved_note": "Fica apenas neste dispositivo.",
    "other_cats": "Outras categorias",
    "about_cat": "Sobre esta categoria",
    "en_more": "Mais {n} ferramentas desta categoria em inglês →",
    "en_only": "Esta categoria ainda não tem ferramentas em português de Portugal. Veja as versões em inglês:",
    "crumb_cat": "Categoria",
    "meta_cat": "Categoria",
    "meta_where": "Onde usar",
    "meta_where_v": "web · Android · iPhone · PC",
    "meta_price": "Preço",
    "meta_price_v": "grátis · sem registo",
    "chip_updated": "Atualizada em {y}",
    "chip_offline": "Funciona sem internet",
    "how_h": "Como usar · 3 passos",
    "step_lbl": "PASSO {n}",
    "step1": "Preencha: {fields}",
    "step1_default": "Introduza os seus valores",
    "step2": "Veja o resultado de imediato, passo a passo",
    "step3": "Guarde nos favoritos ou partilhe",
    "step_sep": ", ",
    "flow_now": "(aqui)",
    "flow_h": "Próximos passos",
    "inst_h": "Instalar como app",
    "inst_tabs": ["Android", "iPhone", "PC"],
    "inst_android": ["Toque em ⤓ Instalar app (ou, no menu ⋮ do Chrome, em Instalar app)",
                     "Confirme «Instalar»",
                     "O ícone «{cat}» aparece no ecrã principal"],
    "inst_iphone": ["Abra esta página no Safari",
                    "Toque em Partilhar (□↑)",
                    "Escolha «Adicionar ao ecrã principal»"],
    "inst_pc": ["No Chrome ou no Edge, clique no ícone de instalar na barra de endereço",
                "Ou use o menu → Instalar app",
                "Abra-a a partir do menu Iniciar ou da Dock"],
    "app_note": "A app reúne as ferramentas de «{cat}» e abre mesmo sem internet depois da primeira visita.",
    "similar_h": "Ferramentas parecidas",
    "vis": ["Agora", "Hoje", "Ontem"],
    "pop_tab": "Mais usadas",
    "new_tab": "Recentes",
    "news_tabs": {"news": "Notícias", "dates": "Datas", "notices": "Avisos"},
    "g12_notice": "Avisos",
    "g12_notice_s": "novidades",
    "g12_faq": "Dúvidas",
    "g12_faq_s": "perguntas",
    "g12_req": "Pedir ferramenta",
    "g12_req_s": "sugira uma",
    "see_all": "Ver tudo →",
    "en_lbl": "em inglês",
    "page_n": "Página {n}",
    "notices_h1": "Avisos e novidades",
    "notices_lead": "As páginas do site que revimos recentemente, com a data da revisão.",
    "faq_h1": "Perguntas frequentes",
    "faq_lead": "Respostas curtas sobre como funcionam as ferramentas.",
    "faq": [
        ["As ferramentas são grátis?", "Sim. São todas grátis e não pedem registo."],
        ["Os meus valores são enviados para algum lado?", "Não. A conta é feita no seu próprio navegador."],
        ["De onde vêm as regras e as tabelas?", "Das fontes oficiais indicadas em cada página (por exemplo, a Autoridade Tributária, a Segurança Social, o Banco de Portugal e o IAVE)."],
        ["O resultado vale como documento oficial?", "Não. Os valores são estimativas para planear e não constituem aconselhamento. Confirme sempre junto da entidade responsável."],
        ["Como guardo uma ferramenta?", "Toque em ☆ Guardar. Aparece em «As minhas ferramentas guardadas» neste dispositivo."],
        ["Encontrei um erro. Como aviso?", "Use a página «Informar um erro» no rodapé do site. Corrigimos o mais depressa possível."]],
    "req_url": "/report-error.html",
    "share_text": "Veja esta ferramenta:",
}


def cat(id_, slug, name, icon, scope, desc, about, ex, subcats=(), examples=(), folds=None, exam=False):
    c = {"id": id_, "slug": slug, "name": name, "icon": icon, "scope": scope, "desc": desc, "about": about, "ex": ex,
         "subcats": [list(x) for x in subcats], "examples": [list(x) for x in examples]}
    if folds:
        c["folds"] = folds
    if exam:
        c["exam"] = True
    return c


CATS = [
    cat("gw", "trabalho-e-salario", "Trabalho e salário", "ic-gw.svg", "local",
        "Salário líquido, subsídio de Natal e salário mínimo, com as tabelas de retenção de IRS e a Segurança Social.",
        "Ferramentas para quem trabalha por conta de outrem em Portugal: do salário bruto ao líquido (retenção na fonte de IRS e 11 % de Segurança Social), o subsídio de Natal líquido e proporcional, e o salário mínimo nacional. Seguem as tabelas de retenção na fonte publicadas pela Autoridade Tributária e são atualizadas quando saem as novas.",
        "salário líquido, subsídio de Natal",
        subcats=[["Salário líquido", "salario/|salario-liquido"], ["Subsídio de Natal", "subsidio-de-natal"], ["Salário mínimo", "salario-minimo"]],
        examples=[["Por salário bruto", "euros-brutos"], ["Subsídio de Natal", "subsidio-de-natal-"]],
        folds=[["Organismos oficiais", [AT, SS, GOV]]]),
    cat("tax", "impostos", "Impostos", "ic-tax.svg", "local",
        "IRS 2026, IRS Jovem, IVA e IMT na compra de casa.",
        "Simuladores de impostos em Portugal: o IRS de 2026 (reembolso ou imposto a pagar), a isenção do IRS Jovem, o IVA a acrescentar ou a retirar de um preço e o IMT com o Imposto do Selo na compra de casa, incluindo o IMT Jovem. Usam as taxas e os escalões publicados pela Autoridade Tributária.",
        "IRS, IVA, IMT",
        subcats=[["IRS", "irs"], ["IVA", "iva"], ["IMT", "imt"]],
        examples=[["Por valor da casa", "imt-casa-"]],
        folds=[["Organismos oficiais", [AT, GOV]]]),
    cat("benefits", "apoios-e-subsidios", "Apoios e subsídios", "ic-benefit.svg", "local",
        "Subsídio de desemprego, subsídio parental e os apoios do Estado: quanto recebe e onde se pede.",
        "Guias e simuladores das prestações sociais: quanto recebe de subsídio de desemprego e durante quanto tempo, o subsídio parental inicial e o resumo dos apoios do Estado em Portugal. Os pedidos fazem-se apenas nos canais oficiais e gratuitos (Segurança Social Direta e gov.pt).",
        "subsídio de desemprego",
        subcats=[["Desemprego", "desemprego"], ["Parentalidade", "parental"], ["Apoios do Estado", "benefits"]],
        examples=[["Por salário bruto", "quanto-recebo"]],
        folds=[["Organismos oficiais", [SS, GOV]]]),
    cat("estate", "casa-e-credito-habitacao", "Casa e crédito habitação", "ic-estate.svg", "local",
        "Prestação do crédito habitação com a Euribor, taxa de esforço e IMI.",
        "Ferramentas para quem compra ou já tem casa: a prestação do crédito habitação com a Euribor e o spread, o prazo de 30 ou de 40 anos, a taxa de esforço e o IMI anual com o IMI familiar e as prestações. Use-as antes de falar com o banco e confirme sempre a FINE e a TAEG.",
        "crédito habitação, IMI",
        subcats=[["Crédito habitação", "credito-habitacao"], ["IMI", "imi"]],
        examples=[["Por valor do crédito", "credito-habitacao/(?:prestacao|credito)"], ["Por VPT", "imi-vpt"]],
        folds=[["Organismos oficiais", [BP, AT]], ["Dados oficiais", [INE]]]),
    cat("save", "poupanca-e-reforma", "Poupança e reforma", "ic-save.svg", "local",
        "Depósito a prazo, juros compostos, objetivo de poupança, fundo de emergência e reforma.",
        "Calcule quanto rendem os seus juros líquidos num depósito a prazo (com a retenção de IRS de 28 % ou o englobamento), quanto crescem as suas poupanças com juros compostos, quanto poupar por mês para um objetivo, de quanto deve ser o fundo de emergência e que capital juntar para a reforma.",
        "depósito a prazo, juros",
        subcats=[["Depósito a prazo", "deposito"], ["Juros compostos", "juros-compostos"], ["Objetivos e emergência", "objetivo|emergencia"], ["Reforma", "reforma"]],
        examples=[["Por montante", "deposito-a-prazo/(?:juros|deposito)"]],
        folds=[["Organismos oficiais", [BP]], ["Dados oficiais", [INE]]]),
    cat("money", "credito-dividas-e-orcamento", "Dívidas e orçamento", "ic-money.svg", "local",
        "Pagar dívidas do cartão e do crédito pessoal, inflação e orçamento 50/30/20.",
        "Em quanto tempo paga uma dívida do cartão de crédito ou um crédito pessoal e quanto paga de juros, quanto vale o seu dinheiro com a inflação e como dividir o salário com a regra 50/30/20.",
        "dívidas, inflação",
        subcats=[["Dívidas", "dividas"], ["Inflação", "inflacao"], ["Orçamento", "orcamento"]],
        folds=[["Organismos oficiais", [BP]], ["Dados oficiais", [INE]]]),
    cat("biz", "recibos-verdes", "Recibos verdes", "ic-biz.svg", "local",
        "Trabalhadores independentes: retenção na fonte, IVA e Segurança Social a recibos verdes.",
        "Simuladores para quem passa recibos verdes: quanto recebe líquido de um recibo, a retenção na fonte de IRS, a isenção de IVA até 15 000 € (art. 53.º do CIVA) e as contribuições trimestrais para a Segurança Social dos trabalhadores independentes.",
        "recibos verdes",
        subcats=[["Recibos verdes", "recibo"]],
        examples=[["Por valor do recibo", "recibo-verde-"]],
        folds=[["Organismos oficiais", [AT, SS]]]),
    cat("tools", "ferramentas-do-dia-a-dia", "Ferramentas do dia a dia", "ic-tools.svg", "local",
        "Dias entre datas, consumo elétrico de um eletrodoméstico e combustível de uma viagem.",
        "Ferramentas práticas para o dia a dia: quantos dias (e dias úteis) há entre duas datas, quanto gasta um eletrodoméstico na fatura da luz e quanto custa o combustível de uma viagem por pessoa.",
        "dias entre datas",
        subcats=[["Datas", "datas"], ["Eletricidade", "eletric"], ["Combustível", "combustivel"]]),
    cat("exam", "exames-nacionais-e-acesso", "Exames nacionais e acesso", "ic-exam.svg", "local",
        "Exames nacionais de Português (639) com a chave oficial do IAVE, média do secundário e nota de candidatura.",
        "Aqui reunimos os exames finais nacionais do ensino secundário (exames nacionais) com a chave oficial publicada pelo IAVE, para marcar as respostas e ver logo quantas acertou, e as ferramentas da candidatura ao ensino superior: média do secundário, nota de candidatura e nota necessária no exame.",
        "exame nacional, média",
        subcats=[["Exames nacionais", "exames-nacionais"], ["Média e candidatura", "media|candidatura|exame-necessaria"]],
        exam=True,
        folds=[["Organismos oficiais", [IAVE, DGE]]]),
    # ---- comuns (grelha de 12 na barra lateral) — sem ferramentas próprias de Portugal: levam às versões em inglês
    cat("stock", "acoes-e-fundos", "Ações e fundos", "ic-stock.svg", "common",
        "Rendibilidade, dividendos e crescimento de investimentos.",
        "Ferramentas para investir em ações e fundos: rendibilidade, dividendos e crescimento anual.", "dividendos"),
    cat("health", "saude-e-bem-estar", "Saúde e bem-estar", "ic-health.svg", "common",
        "Saúde e bem-estar: resultados apenas informativos.",
        "Ferramentas de saúde e bem-estar. Os resultados são informativos e não substituem a consulta com um médico ou outro profissional de saúde.", "saúde"),
    cat("baby", "gravidez-e-filhos", "Gravidez e filhos", "ic-baby.svg", "common",
        "Gravidez, bebé e filhos.",
        "Ferramentas para a gravidez e os primeiros anos do bebé. Os resultados são informativos e não substituem o acompanhamento médico.", "gravidez"),
    cat("math", "matematica-e-estatistica", "Matemática e estatística", "ic-math.svg", "common",
        "Percentagens, frações, geometria, estatística e mais.",
        "Ferramentas de matemática e estatística com a resolução passo a passo.", "percentagem"),
    cat("sci", "ciencia-e-engenharia", "Ciência e engenharia", "ic-sci.svg", "common",
        "Física, química e engenharia.",
        "Ferramentas de física e química com as fórmulas à vista.", "física"),
    cat("tech", "tecnologia-e-programacao", "Tecnologia e programação", "ic-tech.svg", "common",
        "Bytes, palavras-passe e ferramentas para quem trabalha em tecnologia.",
        "Ferramentas de tecnologia: conversor de bytes, gerador de palavras-passe e mais.", "bytes"),
    cat("conv", "unidades-e-medidas", "Unidades e medidas", "ic-conv.svg", "common",
        "Converta medidas de comprimento, peso, temperatura e mais.",
        "Conversores de unidades e medidas do dia a dia.", "polegadas em cm"),
    cat("games", "jogos", "Jogos", "ic-games.svg", "common",
        "Jogos rápidos no navegador.",
        "Jogos rápidos que funcionam no navegador, sem instalar nada.", "jogos"),
    cat("ai", "ia-e-empresas", "IA e empresas", "ic-ai.svg", "common",
        "Custos de ferramentas de IA e contas para empresas.",
        "Ferramentas sobre custos de inteligência artificial e de empresas.", "IA"),
]

OVERRIDES = {
    A + "salario/": "gw", A + "salario/simulador-salario-liquido.html": "gw", A + "subsidio-de-natal.html": "gw",
    A + "salario-minimo-2027.html": "gw",
    A + "simulador-irs-2026.html": "tax", A + "simulador-irs-jovem.html": "tax", A + "simulador-iva.html": "tax", A + "simulador-imt.html": "tax",
    A + "benefits/": "benefits", A + "desemprego/": "benefits", A + "simulador-subsidio-parental.html": "benefits",
    A + "simulador-credito-habitacao.html": "estate", A + "simulador-imi.html": "estate",
    A + "simulador-deposito-a-prazo.html": "save", A + "calculadora-juros-compostos.html": "save",
    A + "calculadora-objetivo-de-poupanca.html": "save", A + "calculadora-fundo-de-emergencia.html": "save",
    A + "calculadora-poupanca-reforma.html": "save",
    A + "calculadora-pagar-dividas.html": "money", A + "orcamento-familiar-50-30-20.html": "money", A + "calculadora-inflacao.html": "money",
    A + "simulador-recibos-verdes.html": "biz",
    A + "calculadora-dias-entre-datas.html": "tools", A + "calculadora-consumo-eletrico.html": "tools",
    A + "calculadora-gasto-combustivel.html": "tools",
    A + "calculadora-media-secundario.html": "exam", A + "calculadora-nota-de-candidatura.html": "exam",
    A + "calculadora-nota-exame-necessaria.html": "exam",
}
RULES = [[A + "salario/", "gw"], [A + "subsidio-de-natal/", "gw"], [A + "imt/", "tax"], [A + "benefits/", "benefits"],
         [A + "desemprego/", "benefits"], [A + "credito-habitacao/", "estate"], [A + "imi/", "estate"],
         [A + "deposito-a-prazo/", "save"], [A + "recibos-verdes/", "biz"]]
# tabelas por valor (exemplos): ficam no separador «Exemplos» e no fim das listas
EXAMPLE_PREFIXES = [A + "salario/%d" % i for i in range(1, 10)] + [
    A + "subsidio-de-natal/subsidio-de-natal-1000", A + "subsidio-de-natal/subsidio-de-natal-2000",
    A + "subsidio-de-natal/subsidio-de-natal-salario-minimo",
    A + "desemprego/quanto-recebo", A + "imt/imt-casa-", A + "imi/imi-vpt-",
    A + "credito-habitacao/prestacao-", A + "credito-habitacao/credito-habitacao-200000",
    A + "deposito-a-prazo/juros-deposito", A + "deposito-a-prazo/deposito-a-prazo-100000",
    A + "recibos-verdes/recibo-verde-"]

# páginas em português do Brasil dentro de /pt/ (lang="pt-BR", hreflang pt-BR nas outras línguas) e o conversor BRL/IOF
EXCLUDE = [A + x for x in (
    "iq-test.html", "calculator.html", "korean-saju-calculator.html", "age-calculator.html", "mbti-compatibility.html",
    "personality-test.html", "loan-calculator.html", "pregnancy-due-date-calculator.html", "bmi-calculator.html",
    "scientific-calculator.html", "root-exponent-calculator.html", "fraction-calculator.html", "korean-name-generator.html",
    "percentage-calculator.html", "conversor-moedas.html")]

NAMES = {
    A + "salario/": "Salário líquido 2026: tabelas",
    A + "salario/simulador-salario-liquido.html": "Simulador de salário líquido 2026",
    A + "subsidio-de-natal.html": "Subsídio de Natal líquido 2026",
    A + "salario-minimo-2027.html": "Salário mínimo 2027",
    A + "simulador-irs-2026.html": "IRS 2026: pagar ou receber",
    A + "simulador-irs-jovem.html": "IRS Jovem 2026",
    A + "simulador-iva.html": "IVA: acrescentar ou retirar",
    A + "simulador-imt.html": "IMT 2026 e Imposto do Selo",
    A + "benefits/": "Apoios do Estado 2026",
    A + "desemprego/": "Subsídio de desemprego 2026",
    A + "simulador-subsidio-parental.html": "Subsídio parental inicial",
    A + "simulador-credito-habitacao.html": "Prestação do crédito habitação",
    A + "simulador-imi.html": "IMI 2026: quanto vou pagar",
    A + "simulador-deposito-a-prazo.html": "Depósito a prazo: juros líquidos",
    A + "calculadora-juros-compostos.html": "Juros compostos",
    A + "calculadora-objetivo-de-poupanca.html": "Objetivo de poupança",
    A + "calculadora-fundo-de-emergencia.html": "Fundo de emergência",
    A + "calculadora-poupanca-reforma.html": "Poupança para a reforma",
    A + "calculadora-pagar-dividas.html": "Pagar dívidas",
    A + "orcamento-familiar-50-30-20.html": "Orçamento 50/30/20",
    A + "calculadora-inflacao.html": "Inflação e poder de compra",
    A + "simulador-recibos-verdes.html": "Recibos verdes 2026",
    A + "calculadora-dias-entre-datas.html": "Dias entre datas",
    A + "calculadora-consumo-eletrico.html": "Consumo elétrico",
    A + "calculadora-gasto-combustivel.html": "Combustível da viagem",
    A + "calculadora-media-secundario.html": "Média do secundário",
    A + "calculadora-nota-de-candidatura.html": "Nota de candidatura",
    A + "calculadora-nota-exame-necessaria.html": "Nota necessária no exame",
}

EXL = A + "exames/exames-nacionais/"
CARDS = {
    EXL: {"sub": "Grupo II de escolha múltipla (versões 1 e 2) e texto do Grupo III, de 2018 a 2026.",
          "desc": "Marque as respostas e veja logo quantas acertou com a chave oficial do IAVE.",
          "uses": ["Quantas acertei no exame de Português?", "Chave oficial do IAVE"]},
}

SEASONS = [
    {"months": [12, 1, 2], "title": "Fim de ano: subsídio de Natal, salário mínimo e IRS", "sd": "O que mais se procura agora",
     "items": [A + "subsidio-de-natal.html", A + "salario-minimo-2027.html", A + "salario/", A + "simulador-irs-2026.html"]},
    {"months": [3, 4, 5], "title": "Época do IRS e do IMI", "sd": "O que mais se procura agora",
     "items": [A + "simulador-irs-2026.html", A + "simulador-irs-jovem.html", A + "deposito-a-prazo/englobamento-juros-irs.html", A + "simulador-imi.html"]},
    {"months": [6, 7, 8], "title": "Exames nacionais e candidatura", "sd": "O que mais se procura agora",
     "items": [EXL, A + "calculadora-media-secundario.html", A + "calculadora-nota-de-candidatura.html", A + "calculadora-nota-exame-necessaria.html"]},
    {"months": [9, 10, 11], "title": "Casa, crédito e poupança", "sd": "O que mais se procura agora",
     "items": [A + "simulador-credito-habitacao.html", A + "simulador-imt.html", A + "simulador-deposito-a-prazo.html", A + "orcamento-familiar-50-30-20.html"]},
]
PICK = {"title": "Exame nacional de Português (639): corrija com a chave do IAVE",
        "text": "Grupo II de escolha múltipla nas versões 1 e 2, de 2018 a 2026, e o texto do Grupo III com os critérios de classificação oficiais.",
        "href": EXL, "sec": "Destaque da semana",
        "sd": "Uma ferramenta que vale a pena conhecer", "omr_title": "Folha de respostas"}
TOPICS = [
    {"name": "Salário", "icon": "ic-gw.svg", "items": [A + "salario/", A + "salario/simulador-salario-liquido.html", A + "subsidio-de-natal.html", A + "salario-minimo-2027.html"]},
    {"name": "Impostos", "icon": "ic-tax.svg", "items": [A + "simulador-irs-2026.html", A + "simulador-irs-jovem.html", A + "simulador-iva.html", A + "simulador-imt.html"]},
    {"name": "Casa", "icon": "ic-estate.svg", "items": [A + "simulador-credito-habitacao.html", A + "simulador-imi.html", A + "simulador-imt.html", A + "credito-habitacao/taxa-de-esforco-credito-habitacao.html"]},
    {"name": "Poupar", "icon": "ic-save.svg", "items": [A + "simulador-deposito-a-prazo.html", A + "calculadora-juros-compostos.html", A + "calculadora-objetivo-de-poupanca.html", A + "calculadora-fundo-de-emergencia.html"]},
    {"name": "Recibos verdes", "icon": "ic-biz.svg", "items": [A + "simulador-recibos-verdes.html", A + "recibos-verdes/retencao-na-fonte-recibos-verdes.html", A + "recibos-verdes/iva-recibos-verdes-isencao-15000-euros.html", A + "recibos-verdes/seguranca-social-recibos-verdes-2026.html"]},
    {"name": "Escola", "icon": "ic-exam.svg", "items": [EXL, A + "calculadora-media-secundario.html", A + "calculadora-nota-de-candidatura.html", A + "calculadora-nota-exame-necessaria.html"]},
]
FLOWS = [
    {"title": "O seu salário", "items": [A + "salario/simulador-salario-liquido.html", A + "subsidio-de-natal.html", A + "simulador-irs-2026.html", A + "simulador-irs-jovem.html"]},
    {"title": "Comprar casa", "items": [A + "simulador-credito-habitacao.html", A + "credito-habitacao/taxa-de-esforco-credito-habitacao.html", A + "simulador-imt.html", A + "simulador-imi.html"]},
    {"title": "Pôr o dinheiro a render", "items": [A + "calculadora-fundo-de-emergencia.html", A + "simulador-deposito-a-prazo.html", A + "calculadora-juros-compostos.html", A + "calculadora-poupanca-reforma.html"]},
    {"title": "Dívidas e orçamento", "items": [A + "orcamento-familiar-50-30-20.html", A + "calculadora-pagar-dividas.html", A + "calculadora-inflacao.html", A + "calculadora-objetivo-de-poupanca.html"]},
    {"title": "Se ficar sem emprego", "items": [A + "desemprego/", A + "benefits/", A + "calculadora-fundo-de-emergencia.html"]},
    {"title": "Trabalhar a recibos verdes", "items": [A + "simulador-recibos-verdes.html", A + "recibos-verdes/retencao-na-fonte-recibos-verdes.html", A + "recibos-verdes/seguranca-social-recibos-verdes-2026.html", A + "recibos-verdes/iva-recibos-verdes-isencao-15000-euros.html"]},
    {"title": "Entrar no ensino superior", "items": [A + "calculadora-media-secundario.html", A + "calculadora-nota-exame-necessaria.html", A + "calculadora-nota-de-candidatura.html", EXL]},
]

EX = "exames-nacionais"
PNA = "prova-nacional-de-acesso"
E = {
    "solve_slug": "corrigir.html",
    "essay_slug": "escrever-texto.html",
    "names": {EX: "Exame nacional de Português (639)", PNA: "PNA – Prova Nacional de Acesso (medicina)"},
    "full": {EX: "Exames Finais Nacionais do Ensino Secundário"},
    "full_fmt": " – {full}",
    "full_round": False,
    "orgs": {EX: "IAVE", PNA: "ACSS"},
    "notes": {EX: "A prova é classificada de 0 a 200 pontos. Aqui corrige os itens de escolha múltipla do Grupo II com a chave oficial (versão 1 ou 2); nas provas mais recentes alguns itens são opcionais e contam os 3 com melhor pontuação. O texto do Grupo III autoavalia-se com os critérios de classificação oficiais."},
    "part_first": True,
    "cad_nq": True,
    "title_max": 65,  # 2018–2019: 5 itens; desde 2022: 7 itens
    "cad_lower": False,
    "cad_rx": "^$",
    "home_h1_html": "Exames nacionais <b>com a chave oficial do IAVE</b>",
    "home_lead": "Exames finais nacionais do ensino secundário (exames nacionais) com a chave oficial do IAVE: Português (639), com o Grupo II de escolha múltipla e o texto do Grupo III. Também a média do secundário, a nota de candidatura e a nota necessária no exame. A PNA (Prova Nacional de Acesso) está em preparação.",
    "search_ph": "Pesquisar: exame, média",
    "rows": [["Por ano", "years"], ["Ensino secundário", "group:vestibular"], ["Medicina", "group:licenca"], ["Por disciplina", "subjects"], ["Atalhos", "links"]],
    "subjects": [["Português (639)", "Grupo II"]],
    "links": [["Média do secundário", A + "calculadora-media-secundario.html"], ["Nota de candidatura", A + "calculadora-nota-de-candidatura.html"],
              ["Nota necessária no exame", A + "calculadora-nota-exame-necessaria.html"]],
    "result_link": A + "calculadora-nota-de-candidatura.html",
    "groups": {"vestibular": "Ensino secundário", "outro": "Outras provas", "licenca": "Medicina",
               "servidor": "Outras provas", "policia": "Outras provas", "militar": "Outras provas", "professor": "Outras provas"},
    "tabs": ["Ensino secundário", "Medicina", "Todas"],
    "tabs_all": "Todas",
    "ban_new": "Novo: {exam} {year} com correção imediata",
    "ban_sub": "Chave oficial · respostas certas de imediato",
    "solve_h": "Provas para resolver",
    "solve_sd": "Escolha pelo tipo de prova",
    "latest_h": "Últimas provas publicadas",
    "most_h": "As mais resolvidas",
    "most_empty": "Quando as pessoas começarem a resolver provas aqui, vai ver as mais escolhidas.",
    "about_h": "Sobre esta secção",
    "about": "Aqui reunimos provas oficiais publicadas pela entidade que as aplica, com a chave oficial, para as resolver no navegador e sem registo. Só publicamos os anos cuja chave conferimos com o documento oficial; os outros aparecem «em preparação».",
    "prep": "em preparação",
    "resolve": "▶ Resolver",
    "write": "✎ Escrever o texto",
    "year_col": "Ano",
    "files_col": "Provas e correção",
    "tab_all": "Todas",
    "essay_tab": "Texto (Grupo III)",
    "list_h1": "{exam}: <b>provas oficiais</b> {y0}–{y1}",
    "list_title": "{exam}: provas {y0}–{y1} com chave",
    "list_desc": "{exam}. Provas oficiais com a chave do {org}: marque as respostas do Grupo II na folha e veja logo quantas acertou.",
    "chips_org": "{org} · oficial",
    "chips_q": "{n} itens",
    "chips_opt": "{n} opções",
    "chips_days": "{n} provas",
    "chips_essay": "texto",
    "saved_h": "⭐ As minhas provas guardadas",
    "saved_empty": "Toque em ☆ numa prova para a ter aqui. Fica apenas neste dispositivo.",
    "save": "☆ Guardar prova",
    "saved": "★ Prova guardada",
    "round_title": "{exam} {year}: prova oficial e chave",
    "round_desc": "{exam} {year} oficial com a chave do {org}.",
    "round_h1": "{exam} {year} <b>chave e prova para praticar</b>",
    "round_lead": "{exam} {year} (exames nacionais), com a chave oficial do {org}. ▶ Resolver abre uma janela nova com a folha de respostas e corrige assim que terminar.",
    "applied": "realizado a {d}",
    "pick_part": "Escolha a parte. Ao lado de cada uma, ▶ abre a folha de respostas; quando a completar, é corrigida de imediato.",
    "file_prova": "Enunciado",
    "file_gab": "Critérios de classificação",
    "file_essay": "Texto: a instrução está no enunciado",
    "official": "ficheiro oficial",
    "whole": "▶ Prova completa {part} · {n} itens{t}",
    "map_h": "Mapa de respostas",
    "map_hint": "toque num número para ver a chave",
    "map_info": "Toque num número para ver a chave oficial e procurar um vídeo com a explicação.",
    "map_video_q": "exame nacional português 639 {year} item {q}",
    "annulled": "anulado",
    "open_item": "(não conta)",
    "gab": "chave",
    "k_nof": "{n} de {o}",
    "vote_h": "Achou a prova difícil?",
    "vote_note": "O seu voto fica neste dispositivo.",
    "votes": ["Muito difícil", "Difícil", "Normal", "Fácil", "Muito fácil"],
    "how_h": "Sobre o {exam} {year}",
    "how_resolver_h": "Como funciona «Resolver»",
    "how_resolver": "Toque em ▶ ao lado de uma parte. Abre-se uma janela nova com a folha de respostas e um relógio; o enunciado abre no site oficial ao lado. Pode sublinhar, destacar e escrever por cima. Quando o tempo acaba, a prova é corrigida sozinha.",
    "tri_h": "Porque a classificação não é só o número de respostas certas",
    "tri": "A classificação final vai de 0 a 200 pontos e soma todos os grupos: itens de escolha múltipla, respostas escritas e o texto do Grupo III. Aqui mostramos certas, erradas e em branco do Grupo II.",
    "faq": [["De onde vêm as chaves?", "Dos critérios de classificação oficiais publicados pelo {org}. Para cada ano, a chave foi conferida com esse documento."],
            ["Posso escolher a versão 1 ou a versão 2?", "Sim. Na folha de respostas escolha a versão da sua prova: a chave muda de acordo com a versão."],
            ["Dá a classificação oficial do exame?", "Não. Mostramos quantas acertou no Grupo II e uma autoavaliação do Grupo III. A classificação oficial é atribuída apenas pelos professores classificadores."]],
    "other_years": "{exam}: outros anos",
    "see_also": "Ver também",
    "src": "Fonte: {org}, enunciados e critérios de classificação oficiais. Os ficheiros abrem a partir do site oficial.",
    "lang_choice": "Versão da prova",
    "lang_opts": {"versao1": "Versão 1", "versao2": "Versão 2"},
    "r_title": "{exam} {year} · {part}",
    "r_pause": "Pausa",
    "r_resume": "Continuar",
    "r_side": "⧉ Lado a lado",
    "r_newtab": "Abrir o enunciado noutro separador",
    "r_close": "✕ Fechar",
    "r_finish": "Terminar",
    "r_card": "Folha de respostas",
    "r_card_hint": "Marque as respostas enquanto lê o enunciado. Toque outra vez para apagar. Quando o tempo acaba, a prova é corrigida sozinha.",
    "r_done": "Respondeu a todos os itens!",
    "r_done_s": "Corrija agora ou volte a rever.",
    "r_done_go": "Corrigir agora",
    "r_done_no": "Rever",
    "r_tools": {"view": "Ver", "tx": "T Texto", "pen": "✎ Caneta", "pen2": "Caneta vermelha", "ul": "Sublinhar",
                "hl": "Marcador", "er": "Borracha", "undo": "↶", "redo": "↷", "clear": "Apagar tudo"},
    "r_page": "pág.",
    "r_iframe_note": "O enunciado abre a partir do site oficial. Se não aparecer aqui, use «Abrir o enunciado noutro separador» ou «Lado a lado». A caneta desenha numa camada de treino por cima.",
    "r_nopdf": "O enunciado deste ano não abre aqui. Marque à direita, na folha de respostas, o que respondeu: a correção usa a chave oficial.",
    "r_res_h": "O seu resultado",
    "r_ok": "Certas",
    "r_wrong": "Erradas",
    "r_blank": "Em branco",
    "r_score": "Certas que contam",
    "r_dec": ",",
    "r_by_area": "Por grupo",
    "r_wrong_list": "Errou em",
    "r_redo": "Repetir só as erradas",
    "r_again": "Começar de novo",
    "r_video": "▶ Vídeo com a explicação",
    "r_video_q": "exame nacional português 639 {year} item {q} correção",
    "r_sisu": "Mais ferramentas",
    "r_whole": "Prova completa",
    "r_hist_h": "Histórico",
    "r_hist_empty": "Aqui aparecem as suas tentativas corrigidas.",
    "r_autosave_h": "Guarda sozinho",
    "r_autosave": ["As suas respostas e o tempo que falta ficam guardados: quando voltar, vai ver «Continuar».",
                   "Os traços da caneta e os destaques ficam guardados para cada prova.",
                   "Cada tentativa corrigida vai para o histórico, com «Repetir só as erradas»."],
    "r_continue": "Tem uma prova a meio. Quer continuar onde ficou?",
    "r_continue_yes": "Continuar",
    "r_continue_no": "Começar de novo",
    "r_other_years": "A mesma prova, outros anos",
    "r_timeup": "O tempo acabou. A sua prova já está corrigida.",
    "r_annulled_note": "Os itens anulados não contam.",
    "r_attempt_note": "Só contam os primeiros {n} itens respondidos.",
    "e_title": "{exam} {year} · Texto do Grupo III",
    "e_start": "Começar",
    "e_theme": "Instrução",
    "e_theme_note": "A instrução e os textos de apoio estão no enunciado oficial. Abra-o para os ler.",
    "e_open_pdf": "Abrir o enunciado oficial",
    "e_open_rubric": "Critérios de classificação oficiais",
    "e_sheet": "Folha de resposta",
    "e_lines": "{n} linhas",
    "e_modes": ["Linhas", "✎ Caneta", "⌨ Teclado"],
    "e_ph": "Escreva aqui, como na folha oficial…",
    "e_count": "{l} linhas · {w} palavras",
    "e_limit": "{lim}",
    "e_send": "Entregar e corrigir",
    "e_self_h": "Autoavaliação com os critérios oficiais",
    "e_self_note": "Escolha um nível em cada parâmetro, comparando o seu texto com os critérios de classificação oficiais.",
    "e_total": "Pontuação estimada",
    "e_tips_h": "Antes de entregar",
    "e_video": "▶ Vídeos sobre este texto",
    "e_video_q": "exame nacional português 639 {year} grupo III",
    "e_clear": "Apagar a folha",
    "e_saved": "Rascunho guardado neste dispositivo",
    "side_upcoming": "📅 Próximas provas",
    "side_upcoming_sm": "· datas oficiais",
    "side_solve": "⭐ Resolva uma agora",
    "side_saved": "⭐ As minhas provas guardadas",
    "upcoming": [],  # sem datas: só com fonte oficial
    "t_and": " e ",
    "t_title_0": "{ex} {y}: chave oficial e correção",
    "t_title_1": "{ex} {y}, {a}: chave oficial",
    "t_title_n": "{ex} {y}: chave de {a} e {b}",
    "t_title_s": ["{ex} {y}: chave oficial"],
    "t_desc": "{ex} {y}: {what}, com a chave oficial do {org}{cads}. Marque as respostas numa folha online e veja logo quantas acertou.",
    "t_desc_cads": ", {c}",
    "t_nq": "{n} itens",
    "t_q": "itens",
    "t_cad_h": ": chave e correção",
    "t_file_label_only": True,
    "t_card_only": "Folha de respostas",
    "t_card_only_note": "O enunciado deste ano não está ligado aqui: abra-o no site oficial do IAVE e marque as respostas nesta folha.",
    "t_nopt": "{n} opções ({a}–{b})",
    "t_faq_tri_q": "Quantas respostas certas preciso no {ex} {y}?",
    "t_faq_tri_a": "Não há um número fixo: {tri}",
    "t_faq_score_q": "Como é classificado o {ex}?",
    "t_secs": "{s}: itens {a}–{b}",
    "t_years_q": "Que anos do {ex} estão disponíveis?",
    "t_years_a": "Os anos com chave oficial que conferimos com o documento oficial têm o botão ▶. Os outros aparecem como «{prep}» até os conferirmos.",
    "t_about_ex": "Sobre o {ex}",
    "t_ncad": "provas: {n}",
    "t_home_title": "Exames nacionais (IAVE): Português 639 com chave oficial | {site}",
    "t_no_cad_faq": True,
    "t_cad_faq_q": "Como corrijo o {ex} {y}, {cad}?",
    "t_cad_faq_a": "Nesta página abra «{cad}» e toque em ▶. A folha de respostas já tem a chave oficial{ann}.",
    "t_cad_faq_ann": "; os itens anulados ({q}) não contam",
    "t_hm": "{h} h {m} min",
    "t_m": "{m} min",
}

D = {
    "_note": "Portugal (/pt/) — dados do novo design. Gerado por build/redesign/data/_make_pt.py (2026-12-24); corrigir o script, não este ficheiro.",
    "cc": "pt", "lang": "pt-PT", "country": "Portugal", "flag": "🇵🇹", "site_name": "Hong Life Calculators",
    "year": 2026, "next_year": 2027, "num_locale": "pt-PT", "thousands_sep": NB,
    "cat_dir": "categoria", "exam_dir": "exames", "notices_slug": "novidades.html", "faq_slug": "perguntas-frequentes.html",
    "label_inline_fix": True,
    "bar": ["gw", "tax", "benefits", "estate", "save", "money", "biz", "tools", "exam"],
    "g12": ["stock", "health", "baby", "math", "sci", "tech", "conv", "games", "ai"],
    "en_hubs": {"games": "/en/", "ai": "/en/ai/", "stock": "/en/money/", "sci": "/en/science/", "tech": "/en/tech/",
                "conv": "/en/convert/", "math": "/en/math/", "health": "/en/health/", "baby": "/en/health/"},
    "rules": RULES, "overrides": OVERRIDES, "example_prefixes": EXAMPLE_PREFIXES,
    "exclude": EXCLUDE,
    # o bloco «Você também pode gostar» (<nav>/<section class="hl-rel">) das páginas antigas não tem a marca de fim
    # (<!--/hl:related-->) e liga às páginas pt-BR → o motor tira-o (como nos outros países, onde a marca existe)
    "rel_unclosed": True,
    "label_names": NAMES,
    "medical_cats": ["health", "baby"],
    "medical_note": "Resultado apenas informativo. Não substitui a consulta com um médico ou outro profissional de saúde.",
    "legal_cats": ["gw", "tax", "benefits", "estate", "save", "money", "biz", "stock"],
    "legal_note": "Valores estimados, sem garantia; não constituem aconselhamento jurídico, fiscal ou financeiro. Confirme no Portal das Finanças, na Segurança Social, com a sua entidade patronal ou com o seu banco antes de decidir.",
    "seasons": SEASONS, "pick": PICK, "topics": TOPICS, "flows": FLOWS,
    "folds_default": [ORG, DADOS],
    "share": ["whatsapp", "facebook", "x", "copy"],
    "visitors_api": None, "news": [], "cards": CARDS,
    # rodapé das páginas antigas (e da página inicial): «Contato»/«Termos de uso» são formas do Brasil
    "footer_sub": [[">Contato<", ">Contacto<"], [">Termos de uso<", ">Termos de utilização<"]],
    "s": S, "categories": CATS, "exam": E,
}

# ------------------------------------------------------------------ controlos
cl = json.load(open(os.path.join(HERE, 'cl.json'), encoding='utf-8'))
us = json.load(open(os.path.join(HERE, 'us.json'), encoding='utf-8'))
miss = [k for k in cl['s'] if k not in S]
assert not miss, ('chaves s em falta', miss)
miss = [k for k in cl['exam'] if k not in E and k not in ('part_sub', 'year_min', 'abbr', 'full', 'abbr_fmt', 'full_fmt', 'names', 'orgs', 'notes')]
assert not miss, ('chaves exam em falta', miss)
miss = [k for k in us['exam'] if k not in E and k not in ('part_from_label', 'part_first', 'abbr', 'full', 'abbr_fmt', 'full_fmt', 'names', 'orgs', 'notes', 'part_sub', 'cad_nq', 'year_min')]
assert not miss, ('chaves exam (us) em falta', miss)
txt = json.dumps({k: v for k, v in D.items() if k not in ('_note',)}, ensure_ascii=False)
assert not re.search(r'[\uac00-\ud7a3\u3131-\u318e]', txt), 'coreano nos dados'
# formas do Brasil / espanhol nos textos de ecrã
BAD = [r'\b[Vv]ocê', r'\bcelular', r'\bônibus', r'\btela\b', r'\b[Cc]adastr', r'\b[Bb]aixar\b', r'\bplanilha', r'\baposentadoria',
       r'\bvestibular\b', r'\b[Gg]abarito', r'R\$', r'\b[Cc]ompartilh', r'\b[Ss]alvar\b', r'\b[Ss]alvo\b', r'\b[Dd]igite', r'\bcontato\b', r'\b[Cc]ontato\b',
       r'\barquivo', r'\b[Cc]onfira', r'\bregistro\b', r'\btreinar\b', r'\btime\b', r'\bfatura\b(?! da luz)', r'\baluguel', r'\bimóveis\b', r'\bfinanciamento',
       r'\bporcentag', r'\bônus\b', r'\bequipe\b', r'\bacadêmic', r'\bbebê\b', r'\btelefone celular', r'\baparelho\b',
       r'\b(?:Toque|toque) em ☆ Salvar', r'\bcartão-resposta', r'\bmatéria\b', r'\bquestões\b', r'\bprovas anteriores\b',
       r'\bcalculadoras brasileiras', r'\bBrasil\b', r'\bINSS\b', r'\bFGTS\b', r'\bCLT\b', r'\b13º',
       r'\bBuscar\b', r'\bbuscar\b', r'\bBusca\b', r'\bLink\b', r'\blink\b', r'\b[Pp]egar\b',
       # espanhol
       r'\bcalculadoras de\b(?! [a-z])', r'\bIngresa\b', r'\bpregunta', r'\bguardar en\b', r'\bclave\b', r'\bCompartir\b', r'\benlace\b']
vis = re.sub(r'"/(?:pt|en)/[^"]*"', '', txt)  # sem URL
vis = re.sub(r'"(?:group:)?vestibular[^"]*"', '', vis).replace('">Contato<"', '').replace('">Termos de uso<"', '')  # chaves internas e o texto antigo do footer_sub
hits = [b for b in BAD if re.search(b, vis)]
assert not hits, ('palavras de outra variante', hits)
ART = '/home/claude/_site/assets/art'
if os.path.isdir(ART):
    for ic_ in [c['icon'] for c in D['categories']] + [t['icon'] for t in D['topics']]:
        assert os.path.exists(os.path.join(ART, ic_)), ic_

# ------------------------------------------------------------------ formas do Brasil nas páginas antigas (pt-PT) → português europeu (2026-12-24)
# O motor (patch_redesign.py run) aplica isto ao ficheiro original antes de ler a lista de páginas: título, h1, primeira linha,
# campos, resultados, perguntas e nomes de cartão ficam com as mesmas palavras.
# Página inicial /pt/: o título, a descrição e o og anunciavam QI, saju, gravidez e empréstimo (páginas pt-BR que deixam de estar
# na página de Portugal) → ferramentas de Portugal. A lista «Todas as calculadoras» perde as famílias com páginas pt-BR
# e os nomes de família do Brasil passam a nomes de Portugal. O lang da página passa a pt-PT (o hreflang fica como está —
# ver o relatório: o cluster de línguas aponta /pt/ como pt-BR e não há nenhum cluster com /br/ e /pt/ juntos).
_LI = lambda u, t: '<li><a href="%s">%s</a></li>' % (u, t)
_FAM = lambda ic, n, k, lis: ('<details class="hf-fam"><summary><img src="/assets/art/%s" alt="" width="24" height="24" loading="lazy"><b class="hf-n">%s</b><span>%d</span></summary><ul>%s</ul></details>'
                              % (ic, n, k, ''.join(_LI(u, t) for u, t in lis)))
HUB_DROP = [
    _FAM('ic-money.svg', 'Empréstimos, investimentos e aposentadoria', 1, [('/pt/loan-calculator.html', 'Simulador de empréstimo')]),
    _FAM('ic-health.svg', 'Saúde e horóscopo', 5, [('/pt/iq-test.html', 'Teste de QI'), ('/pt/korean-name-generator.html', 'Qual seria o meu nome coreano?'),
                                                  ('/pt/korean-saju-calculator.html', 'Calculadora de Saju coreano'), ('/pt/mbti-compatibility.html', 'Calculadora de compatibilidade MBTI'),
                                                  ('/pt/personality-test.html', 'Teste dos 16 tipos de personalidade')]),
    _FAM('ic-baby.svg', 'Gravidez e filhos', 1, [('/pt/pregnancy-due-date-calculator.html', 'Calculadora de data provável do parto')]),
    _FAM('ic-math.svg', 'Matemática e estatística', 2, [('/pt/fraction-calculator.html', 'Calculadora de frações'), ('/pt/root-exponent-calculator.html', 'Calculadora de raiz quadrada e potência')]),
]
_T_OLD = 'Calculadoras e Testes Online Grátis | QI, Saju Coreano, Gravidez, Empréstimo — Hong Life'
_T_NEW = 'Salário líquido, IRS 2026, IMT e crédito habitação em Portugal | Hong Life'
_D_OLD = 'Calculadoras e testes grátis em português: teste de QI, teste de personalidade, compatibilidade MBTI, saju coreano, nome coreano, IMC, idade, data do parto, empréstimo e porcentagem.'
_D_NEW = 'Simuladores grátis para Portugal: salário líquido, subsídio de Natal, IRS 2026 e IRS Jovem, IVA, IMT, IMI, crédito habitação, depósito a prazo, recibos verdes e exames nacionais com a chave do IAVE.'
SRC_SUB = {
    A: [('<html lang="pt-BR">', '<html lang="pt-PT">'),
        ('<meta property="og:locale" content="pt_BR">', '<meta property="og:locale" content="pt_PT">'),
        ('<title>%s</title>' % _T_OLD, '<title>%s</title>' % _T_NEW),
        ('<meta name="description" content="%s">' % _D_OLD, '<meta name="description" content="%s">' % _D_NEW),
        ('<meta property="og:title" content="Calculadoras e Testes Online Grátis em Português — Hong Life">',
         '<meta property="og:title" content="Simuladores de Portugal: salário líquido, IRS, IMT e crédito habitação — Hong Life">'),
        ('<meta property="og:description" content="%s">' % _D_OLD, '<meta property="og:description" content="%s">' % _D_NEW),
        ('"name":"Calculadoras e Testes Online Grátis","item":"https://honglifecalc.com/pt/"', '"name":"Simuladores de Portugal","item":"https://honglifecalc.com/pt/"'),
        ('<b class="hf-n">Benefícios do governo</b>', '<b class="hf-n">Apoios e subsídios</b>'),
        ('<b class="hf-n">Imóveis e financiamento</b>', '<b class="hf-n">Casa e crédito habitação</b>'),
        ('<b class="hf-n">Poupança e previdência</b>', '<b class="hf-n">Poupança e depósitos</b>'),
        ('<b class="hf-n">Negócios e renda extra</b>', '<b class="hf-n">Recibos verdes</b>'),
        ('<b class="hf-n">Provas e vestibular</b>', '<b class="hf-n">Exames nacionais e acesso</b>'),
        ] + [(f, '') for f in HUB_DROP],
    A + 'calculadora-juros-compostos.html': [
        ('Calculadora de juros compostos – Com aportes mensais', 'Calculadora de juros compostos – Com entregas mensais')],
    A + 'calculadora-objetivo-de-poupanca.html': [
        ('sobre o que você já tem e sobre cada depósito', 'sobre o que já tem e sobre cada depósito')],
}
for _n in (1400, 1500, 1700, 1800, 2000, 2100, 2200):
    SRC_SUB[A + 'desemprego/quanto-recebo-de-subsidio-de-desemprego-com-%d-euros-brutos.html' % _n] = [('Confira o exemplo.', 'Veja o exemplo.')]
# descrição do IRS Jovem (também copiada nas ligações de outras páginas)
for _u in ('simulador-imi.html', 'simulador-imt.html', 'simulador-irs-2026.html', 'simulador-irs-jovem.html', 'simulador-iva.html',
           'simulador-recibos-verdes.html', 'simulador-subsidio-parental.html'):
    SRC_SUB.setdefault(A + _u, []).append(('quanto poupa de IRS. Digite o seu salário.', 'quanto poupa de IRS. Introduza o seu salário.'))
SRC_SUB[A + 'calculadora-juros-compostos.html'] += [
    ('Simule quanto seu dinheiro rende com juros compostos e aportes mensais', 'Simule quanto rende o seu dinheiro com juros compostos e entregas mensais')]
# ligação ao simulador de empréstimo em reais (página pt-BR) → simulador de crédito habitação de Portugal
_LOAN = ('<a href="/pt/loan-calculator.html">Simulador de empréstimo</a>', '<a href="/pt/simulador-credito-habitacao.html">Simulador de crédito habitação</a>')
for _n in (870, 900, 920, 950, 1000, 1050, 1100, 1150, 1200, 1250, 1300, 1350, 1400, 1450, 1500, 1600, 1700, 1750, 1800, 1900,
           2000, 2100, 2200, 2300, 2400, 2500, 2750, 3000, 3250, 3500, 3750, 4000, 4250, 4500, 4750, 5000):
    SRC_SUB[A + 'salario/%d-euros-brutos-liquido.html' % _n] = [_LOAN]
SRC_SUB[A + 'salario/'] = [_LOAN]
SRC_SUB[A + 'simulador-credito-habitacao.html'] = [
    ('<a class="hl-dlink" href="/pt/loan-calculator.html" style="display:block;margin:12px 0;padding:14px 16px;border-radius:12px;background:#12305C;color:#fff;text-decoration:none;font-weight:700;border-left:5px solid #C9A04A">💳 Simulador de empréstimo pessoal →</a>',
     '<a class="hl-dlink" href="/pt/calculadora-pagar-dividas.html" style="display:block;margin:12px 0;padding:14px 16px;border-radius:12px;background:#12305C;color:#fff;text-decoration:none;font-weight:700;border-left:5px solid #C9A04A">💳 Pagar dívidas e crédito pessoal →</a>')]
SRC_SUB[A + 'calculadora-inflacao.html'] = [
    ('e quanto seu dinheiro vai valer de verdade.', 'e quanto vai valer realmente o seu dinheiro.'),
    ('Informe um valor, a inflação anual', 'Indique um valor, a inflação anual')]
SRC_SUB[A + 'calculadora-fundo-de-emergencia.html'] = [('Informe seus gastos mensais', 'Indique os seus gastos mensais')]
SRC_SUB[A + 'calculadora-consumo-eletrico.html'] = [('Informe a potência', 'Indique a potência')]
SRC_SUB[A + 'calculadora-gasto-combustivel.html'] = [('Informe a distância', 'Indique a distância')]
SRC_SUB[A + 'orcamento-familiar-50-30-20.html'] = [('Informe sua renda líquida mensal.', 'Indique o seu rendimento líquido mensal.')]
_after = json.dumps([b for v in SRC_SUB.values() for a, b in v], ensure_ascii=False)
_bad = [b for b in BAD if re.search(b, re.sub(r'"/(?:pt|en)/[^"]*"|https?://[^"\s]*', '', _after))]
assert not _bad, ('src_sub: palavras de outra variante', _bad)
D['src_sub'] = {u: [list(p) for p in v] for u, v in SRC_SUB.items()}
out = os.path.join(HERE, 'pt.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(txt))
