"""스위스(/ch/) 나라 데이터 만들기 (2026-12-24) — 독일 파일(de.json, 독일어 틀)을 틀로 읽어 스위스 표준독일어로 바꿔 ch.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_ch.py
- /ch/ 페이지는 모두 독일어(html lang="de-CH", 22쪽) — 프랑스어·이탈리아어 쪽 없음(그래서 exclude 없음).
- 스위스 표준독일어: ß 대신 ss, 따옴표 «…», 낱말 Lohn·Ferien·MWST·AHV/IV/EO·BVG·Pensionskasse·Säule 3a·Krankenkasse·Kanton.
- 숫자 천 단위 ’ (기존 스위스 페이지와 같은 CHF 1’000 꼴), 날짜 DD.MM.YYYY.
- 엔진이 /ch/ 만 읽으므로 기존 첫 화면의 독일(/de/) 계산기 링크는 분야에 안 들어감.
- 시험: build/exams/ch/ems.json (EMS) 은 ready.json 에 없음 → '준비 중'."""
import copy, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'de.json'), encoding='utf-8'))
Z = lambda f: '/ch/%s.html' % f  # noqa


def swiss(o):
    """독일 틀 글자 → 스위스 표기: ß → ss, „…“ → «…»"""
    if isinstance(o, str):
        o = o.replace('ß', 'ss')
        o = re.sub(r'„([^“]*)“', r'«\1»', o)
        return o
    if isinstance(o, list):
        return [swiss(x) for x in o]
    if isinstance(o, dict):
        return {k: swiss(v) for k, v in o.items()}
    return o


# ------------------------------------------------------------------ 공식 기관 (첫 화면 주소만)
ESTV = ['Eidgenössische Steuerverwaltung (ESTV)', 'https://www.estv.admin.ch/']
AHV = ['AHV/IV – Informationsstelle', 'https://www.ahv-iv.ch/']
BFS = ['Bundesamt für Statistik (BFS)', 'https://www.bfs.admin.ch/']
SNB = ['Schweizerische Nationalbank (SNB)', 'https://www.snb.ch/']
CHCH = ['ch.ch – Behördeninformationen', 'https://www.ch.ch/']
ZTD = ['ZTD Universität Freiburg – EMS', 'https://www.unifr.ch/ztd/']

D = {
    '_note': 'Schweiz (/ch/, html lang de-CH). Erzeugt von data/_make_ch.py — im Skript ändern, nicht in dieser Datei',
    'cc': 'ch', 'lang': 'de-CH', 'country': 'Schweiz', 'flag': '🇨🇭', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'de-CH',
    'cat_dir': 'kategorie', 'exam_dir': 'pruefungen', 'notices_slug': 'hinweise.html', 'faq_slug': 'fragen.html',
    # 날짜 24.12.2026 (사이드바·공지 목록), 시험 날짜도 같은 꼴(gen_exams: date_sep)
    'date_sep': '.', 'date_fmt': '{dd}.{mm}.{y}', 'notices_date_local': True,
    # 첫 화면 예시 숫자: 기존 스위스 페이지 표기 CHF 6’500
    'thousands_sep': '\u2019',
    'label_inline_fix': True,
    'bar': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'car', 'tools', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'health': '/en/health/', 'baby': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/',
                'tech': '/en/tech/', 'conv': '/en/convert/', 'games': '/en/sports/', 'ai': '/en/ai/', 'stock': '/en/money/'},
    # 스위스에서 많이 쓰는 순서(지시대로): 왓츠앱 → 페이스북 → X → 링크 복사
    'share': ['whatsapp', 'facebook', 'x', 'copy'],
    'visitors_api': None,
    'news': [],
    'cards': {},
    'medical_cats': ['health', 'baby'],
    'medical_note': 'Ergebnis zur Information. Ersetzt keine Untersuchung oder Beratung durch eine Ärztin, einen Arzt oder andere Fachpersonen.',
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'car', 'stock'],
    'legal_note': 'Geschätzte Werte ohne Gewähr – keine Steuer-, Rechts- oder Anlageberatung. Prüfen Sie im Zweifel bei der Steuerverwaltung Ihres Kantons, Ihrer AHV-Ausgleichskasse, Ihrer Pensionskasse oder Ihrer Bank nach.',
}

# ------------------------------------------------------------------ 분야 넣기 (/ch/ 페이지 21개 + 지원 안내 전부 직접 지정)
D['rules'] = [['/ch/benefits/', 'benefits'], ['/ch/pruefungen/', 'exam']]
D['example_prefixes'] = []
OV = {
    'gw': ['brutto-netto-rechner', 'stundenlohn-ferienentschaedigung-rechner', 'ueberstunden-rechner'],
    'tax': ['mwst-rechner'],
    'benefits': ['arbeitslosengeld-rechner', 'mutterschaftsentschaedigung-rechner'],
    'estate': ['mieten-oder-kaufen-rechner'],
    'save': ['saeule-3a-rechner', 'altersvorsorge-rechner', 'sparziel-rechner', 'notgroschen-rechner'],
    'money': ['haushaltsbudget-rechner', 'schuldenabbau-rechner', 'vermoegen-berechnen'],
    'car': ['auto-import-rechner'],
    'tools': ['waehrungsrechner', 'rabatt-rechner', 'tage-rechner', 'feiertage-2027'],
    'stock': ['rendite-rechner-cagr'],
}
D['overrides'] = {Z(f): cid for cid, fs in OV.items() for f in fs}
D['overrides']['/ch/benefits/'] = 'benefits'

# 카드·목록 이름: 짧게, 'Rechner' 낱말 없이 (사람들이 실제로 치는 말)
D['label_names'] = {
    Z('brutto-netto-rechner'): 'Brutto-Netto-Lohn 2026',
    Z('stundenlohn-ferienentschaedigung-rechner'): 'Stundenlohn mit Ferienzuschlag',
    Z('ueberstunden-rechner'): 'Überstunden: 25 % Zuschlag',
    Z('mwst-rechner'): 'MWST hinzu- und herausrechnen',
    Z('arbeitslosengeld-rechner'): 'ALV-Taggeld 2026',
    Z('mutterschaftsentschaedigung-rechner'): 'Mutterschaftsentschädigung (EO)',
    '/ch/benefits/': 'Sozialleistungen im Überblick',
    Z('mieten-oder-kaufen-rechner'): 'Mieten oder kaufen?',
    Z('saeule-3a-rechner'): 'Säule 3a: Steuerersparnis 2026',
    Z('altersvorsorge-rechner'): 'Rentenlücke und Vorsorge',
    Z('sparziel-rechner'): 'Sparziel: monatliche Sparrate',
    Z('notgroschen-rechner'): 'Notgroschen: wie viel Reserve?',
    Z('haushaltsbudget-rechner'): 'Budget 50/30/20',
    Z('schuldenabbau-rechner'): 'Wann bin ich schuldenfrei?',
    Z('vermoegen-berechnen'): 'Nettovermögen',
    Z('auto-import-rechner'): 'Auto importieren: Abgaben',
    Z('waehrungsrechner'): 'Franken umrechnen',
    Z('rabatt-rechner'): 'Preis nach Rabatt',
    Z('tage-rechner'): 'Tage zwischen zwei Daten',
    Z('feiertage-2027'): 'Feiertage 2027 und Brückentage',
    Z('rendite-rechner-cagr'): 'Jährliche Rendite (CAGR)',
}

# 원래 쪽에 남은 독일(독일 본국) 낱말·규칙 → 스위스 (src_sub, 쪽 목록을 읽기 전에 원본에 적용)
D['src_sub'] = {
    # 독일 세법(저축자 공제 1.000 €)이 스위스 쪽에 남아 있었음 → 스위스 규칙(소득·재산으로 신고, 은행 이자에 원천징수세)
    Z('sparziel-rechner'): [['Zinsen über dem Sparerpauschbetrag (1.000 €) sind steuerpflichtig.',
                             'Zinsen sind in der Schweiz als Einkommen steuerbar; auf Bankzinsen kann die Verrechnungssteuer abgezogen werden, die Sie mit der Steuererklärung zurückfordern.']],
    Z('notgroschen-rechner'): [['Der Notgroschen gehört aufs Tagesgeldkonto.', 'Der Notgroschen gehört auf ein Sparkonto, über das Sie jederzeit verfügen können.']],
    Z('vermoegen-berechnen'): [['Konten und Tagesgeld (CHF)', 'Konten und Sparkonten (CHF)'], ['Restschuld Baufinanzierung (CHF)', 'Restschuld Hypothek (CHF)'],
                               ['Dispo und Kreditkarten (CHF)', 'Kontoüberzug und Kreditkarten (CHF)']],
    Z('schuldenabbau-rechner'): [['Rückzahlung von Dispo, Kreditkarte oder Ratenkredit', 'Rückzahlung von Kontoüberzug, Kreditkarte oder Konsumkredit'],
                                 ['Dispozinsen liegen oft über 10 %. Eine Umschuldung in einen günstigeren Ratenkredit',
                                  'Zinsen für Kontoüberzug und Kreditkarten liegen oft über 10 %. Eine Umschuldung in einen günstigeren Konsumkredit']],
    Z('mieten-oder-kaufen-rechner'): [['Kaufpreis, Eigenkapital, Bauzins, vergleichbare Kaltmiete und Anlagedauer eingeben.',
                                       'Kaufpreis, Eigenkapital, Hypothekarzins, vergleichbare Nettomiete und Anlagedauer eingeben.'],
                                      ['Bauzins (%)', 'Hypothekarzins (%)'],
                                      ['Instandhaltung, Grundsteuer, Versicherung (% p. a.)', 'Unterhalt, Liegenschaftssteuer, Versicherung (% p. a.)'],
                                      ['Kaufnebenkosten (Grunderwerbsteuer, Notar, Makler)', 'Kaufnebenkosten (Handänderungssteuer, Notariat, Grundbuch)']],
    Z('haushaltsbudget-rechner'): [['direkt nach dem Gehaltseingang', 'direkt nach dem Lohneingang']],
    Z('feiertage-2027'): [['Urlaubsplaner', 'Ferienplaner'], ['Urlaubstag', 'Ferientag'], ['maßgeblich', 'massgeblich']],
    Z('rendite-rechner-cagr'): [['gleichmäßige', 'gleichmässige']],
    # Handy 390 px: langes Wort in der gestapelten Tabelle wurde am Rand abgeschnitten → weicher Trennstrich
    Z('brutto-netto-rechner'): [['<td data-l="Abzug">AHV (Alters- und Hinterlassenenversicherung)</td>', '<td data-l="Abzug">AHV (Alters- und Hinterlassenen&shy;versicherung)</td>']],
    Z('mutterschaftsentschaedigung-rechner'): [['<td data-l="Leistung">Mutterschaftsentschädigung</td>', '<td data-l="Leistung">Mutterschafts&shy;entschädigung</td>']],
    # alte Liste «Alle Rechner» auf der Startseite (bleibt erhalten): Kategoriename wie in Deutschland
    '/ch/': [['Arbeit &amp; Gehalt', 'Arbeit &amp; Lohn']],
}

FOLDS_DEFAULT = [['Sozialversicherungen', [AHV]], ['Steuern', [ESTV]], ['Behörden', [CHCH]]]
D['folds_default'] = FOLDS_DEFAULT


def cat(cid, slug, name, scope, desc, about, ex, subcats=(), examples=(), folds=None, exam=False):
    c = {'id': cid, 'slug': slug, 'name': name, 'icon': {'benefits': 'ic-benefit.svg'}.get(cid, 'ic-%s.svg' % cid), 'scope': scope}
    if exam:
        c['exam'] = True
    c.update({'desc': desc, 'about': about, 'ex': ex, 'subcats': [list(x) for x in subcats], 'examples': [list(x) for x in examples]})
    if folds:
        c['folds'] = folds
    return c


D['categories'] = [
    cat('gw', 'arbeit-und-lohn', 'Arbeit & Lohn', 'local',
        'Brutto-Netto mit AHV/IV/EO, ALV und Pensionskasse (BVG), Stundenlohn mit Ferienzuschlag und Überstunden für 2026.',
        'Rechner für Ihren Lohn in der Schweiz: vom Brutto- zum Nettolohn nach den Abzügen für AHV/IV/EO, ALV, Nichtberufsunfall und Pensionskasse (BVG), '
        'der Stundenlohn mit Ferienentschädigung und die Überstunden mit Zuschlag nach Art. 321c OR. Die Werte gelten für 2026 und werden für 2027 nachgeführt, sobald sie veröffentlicht sind.',
        'Brutto-Netto, Überstunden',
        [['Brutto-Netto', 'brutto-netto'], ['Stundenlohn & Ferien', 'stundenlohn|ferien'], ['Überstunden', 'ueberstunden']], [],
        [['Sozialversicherungen', [AHV]], ['Steuern', [ESTV]], ['Behörden', [CHCH]]]),
    cat('tax', 'steuern-und-mwst', 'Steuern & MWST', 'local',
        'Mehrwertsteuer (MWST) hinzurechnen oder herausrechnen – mit Normalsatz, reduziertem Satz und Beherbergungssatz.',
        'Rechner zur Mehrwertsteuer (MWST) nach den Steuersätzen der Eidgenössischen Steuerverwaltung (ESTV): einen Betrag ohne MWST in einen Betrag mit MWST umrechnen und umgekehrt. '
        'Die Steuerersparnis mit der Säule 3a finden Sie unter «Vorsorge & Sparen», die Abgaben beim Autoimport unter «Auto & Verkehr».',
        'MWST',
        [['MWST', 'mwst']], [],
        [['Steuern', [ESTV]], ['Statistik', [BFS]], ['Behörden', [CHCH]]]),
    cat('benefits', 'sozialversicherungen', 'Sozialversicherungen', 'local',
        'ALV-Taggeld, Mutterschafts- und Vaterschaftsentschädigung (EO) und staatliche Leistungen im Überblick.',
        'Rechner und Überblick zu den Schweizer Sozialversicherungen: das Taggeld der Arbeitslosenversicherung (ALV), die Mutterschafts- und Vaterschaftsentschädigung der Erwerbsersatzordnung (EO) '
        'sowie Familienzulagen, Prämienverbilligung der Krankenkasse, AHV und Ergänzungsleistungen. Massgebend sind immer die Ausgleichskasse, die Arbeitslosenkasse und die Stellen Ihres Kantons.',
        'ALV-Taggeld, Mutterschaft',
        [['Arbeitslosigkeit', 'arbeitslos'], ['Mutterschaft & Vaterschaft', 'mutterschaft'], ['Leistungen', 'benefits']], [],
        [['AHV/IV/EO', [AHV]], ['Behörden', [CHCH]], ['Statistik', [BFS]]]),
    cat('estate', 'wohnen-und-eigentum', 'Wohnen & Eigentum', 'local',
        'Mieten oder kaufen? Wohneigentum mit Hypothek und Eigenkapital gegen die Miete vergleichen.',
        'Vergleichen Sie Wohneigentum und Miete: Eigenkapital in der eigenen Liegenschaft mit Hypothekarzins, Unterhalt und Wertsteigerung gegen ein Depot aus Eigenkapital und gesparter Differenz.',
        'mieten oder kaufen',
        [['Mieten oder kaufen', 'mieten'], ], [],
        [['Zinsen', [SNB]], ['Statistik', [BFS]], ['Behörden', [CHCH]]]),
    cat('save', 'vorsorge-und-sparen', 'Vorsorge & Sparen', 'local',
        'Säule 3a, Rentenlücke neben AHV und Pensionskasse, Sparziel und Notgroschen.',
        'Rechner für Ihre Vorsorge nach dem Drei-Säulen-System: Maximalbetrag und Steuerersparnis der Säule 3a, die Rentenlücke neben der AHV (1. Säule) und der Pensionskasse/BVG (2. Säule), '
        'die Sparrate für ein Sparziel und die Höhe des Notgroschens.',
        'Säule 3a, Rentenlücke',
        [['Säule 3a', 'saeule-3a'], ['Altersvorsorge', 'altersvorsorge'], ['Sparen', 'sparziel|notgroschen']], [],
        [['AHV', [AHV]], ['Steuern', [ESTV]], ['Zinsen', [SNB]]]),
    cat('money', 'budget-und-schulden', 'Budget & Schulden', 'local',
        'Haushaltsbudget nach 50/30/20, Schulden abbauen und Nettovermögen.',
        'Rechner für das Haushaltsbudget nach der 50/30/20-Regel, für den Abbau von Kreditkarten- und Konsumkreditschulden und für das eigene Nettovermögen.',
        'Budget, Schulden',
        [['Budget', 'budget'], ['Schulden', 'schulden'], ['Vermögen', 'vermoegen']], [],
        [['Preise', [BFS]], ['Zinsen', [SNB]], ['Behörden', [CHCH]]]),
    cat('car', 'auto-und-verkehr', 'Auto & Verkehr', 'local',
        'Auto in die Schweiz importieren: Automobilsteuer, Mehrwertsteuer und Abgaben.',
        'Was kostet die Einfuhr eines Autos in die Schweiz? Automobilsteuer, Mehrwertsteuer und weitere Abgaben auf den Kaufpreis inklusive Transport.',
        'Auto importieren',
        [['Autoimport', 'auto-import']], [],
        [['Steuern', [ESTV]], ['Statistik', [BFS]], ['Behörden', [CHCH]]]),
    cat('tools', 'alltagshelfer', 'Alltagshelfer', 'local',
        'Franken umrechnen, Preis nach Rabatt, Tage zwischen zwei Daten und Feiertage 2027.',
        'Praktische Rechner für jeden Tag: Franken mit den Referenzkursen in andere Währungen umrechnen, den Preis nach Rabatt, die Tage und Werktage zwischen zwei Daten sowie die Feiertage 2027 mit Brückentagen.',
        'CHF, Rabatt, Tage',
        [['Währung', 'waehrung'], ['Einkaufen', 'rabatt'], ['Datum & Feiertage', 'tage|feiertage']], [],
        [['Wechselkurse', [SNB]], ['Behörden', [CHCH]], ['Statistik', [BFS]]]),
    cat('exam', 'pruefungen-und-studium', 'Prüfungen & Studium', 'local',
        'Eignungstest für das Medizinstudium (EMS) bei Numerus clausus: Auswertung in Vorbereitung.',
        'Hier sammeln wir amtliche Prüfungen zum Auswerten. Den Eignungstest für das Medizinstudium (EMS), der bei Numerus clausus über die Zulassung entscheidet, '
        'führt das Zentrum für Testentwicklung und Diagnostik (ZTD) der Universität Freiburg im Auftrag von swissuniversities durch. Die Testaufgaben werden nicht frei veröffentlicht – '
        'die Auswertung schalten wir erst frei, wenn eine amtliche Testversion mit amtlichen Lösungen frei zugänglich ist und wir sie geprüft haben.',
        'EMS', [], [],
        [['EMS', [ZTD]], ['Behörden', [CHCH]], ['Statistik', [BFS]]], exam=True),
    cat('stock', 'rendite-und-anlagen', 'Rendite & Anlagen', 'common',
        'Durchschnittliche jährliche Rendite (CAGR) einer Geldanlage.',
        'Rechner für Geldanlagen: die durchschnittliche jährliche Rendite (CAGR) aus Anfangs- und Endwert. Vergangene Renditen sind keine Garantie für die Zukunft.',
        'Rendite, CAGR', [], [],
        [['Zinsen', [SNB]], ['Statistik', [BFS]], ['Steuern', [ESTV]]]),
    cat('health', 'gesundheit', 'Gesundheit', 'common', 'BMI, Kalorien, Schlaf und Sport.',
        'Rechner zu Gesundheit und Sport. Die Ergebnisse dienen der Information und ersetzen keinen ärztlichen Rat.', 'BMI, Kalorien'),
    cat('baby', 'schwangerschaft-und-kinder', 'Schwangerschaft & Kinder', 'common', 'Geburtstermin, Eisprung und Rechner für Babys und Kinder.',
        'Rechner für Schwangerschaft und die ersten Jahre mit Kind. Die Ergebnisse ersetzen keine ärztliche Begleitung.', 'Geburtstermin'),
    cat('math', 'mathe-und-statistik', 'Mathe & Statistik', 'common', 'Prozente, Brüche, Geometrie, Gleichungen und Statistik.',
        'Rechner für Mathematik und Statistik – mit dem Rechenweg.', 'Prozent, Dreisatz'),
    cat('sci', 'naturwissenschaft', 'Naturwissenschaft', 'common', 'Physik und Chemie: ohmsches Gesetz, Dichte, Kraft und mehr.',
        'Rechner für Physik und Chemie mit den Formeln zum Nachvollziehen.', 'Ohmsches Gesetz'),
    cat('tech', 'it-und-technik', 'IT & Technik', 'common', 'Bytes umrechnen, Passwörter erzeugen und mehr.',
        'Werkzeuge für IT und Technik.', 'Byte, Passwort'),
    cat('conv', 'einheiten-umrechnen', 'Einheiten umrechnen', 'common', 'Längen, Gewicht, Temperatur und Grössen umrechnen.',
        'Umrechner für Masse und Einheiten im Alltag.', 'Zoll in cm'),
    cat('games', 'spiele-und-sport', 'Spiele & Sport', 'common', 'Kleine Spiele und Sportstatistik im Browser.',
        'Kleine Spiele und Sportrechner, die direkt im Browser laufen – ohne Installation.', 'Spiele'),
    cat('ai', 'ki-und-unternehmen', 'KI & Unternehmen', 'common', 'Kosten von KI-Werkzeugen und Rechnungen für Unternehmen.',
        'Rechner zu Kosten von künstlicher Intelligenz und für Unternehmen.', 'KI'),
]

# ------------------------------------------------------------------ 첫 화면 묶음
D['seasons'] = [
    {'months': [12, 1, 2], 'title': 'Jahreswechsel · Säule 3a und neue Werte 2027', 'sd': 'Was jetzt am häufigsten gesucht wird',
     'items': [Z('saeule-3a-rechner'), Z('feiertage-2027'), Z('brutto-netto-rechner'), Z('haushaltsbudget-rechner')]},
    {'months': [3, 4, 5], 'title': 'Frühling · Steuererklärung und Vorsorge', 'sd': 'Was jetzt am häufigsten gesucht wird',
     'items': [Z('saeule-3a-rechner'), Z('vermoegen-berechnen'), Z('mwst-rechner'), Z('sparziel-rechner')]},
    {'months': [6, 7, 8], 'title': 'Sommer · Ferien und Reisen', 'sd': 'Was jetzt am häufigsten gesucht wird',
     'items': [Z('stundenlohn-ferienentschaedigung-rechner'), Z('waehrungsrechner'), Z('feiertage-2027'), Z('tage-rechner')]},
    {'months': [9, 10, 11], 'title': 'Herbst · Vorsorge und Budget', 'sd': 'Was jetzt am häufigsten gesucht wird',
     'items': [Z('altersvorsorge-rechner'), Z('saeule-3a-rechner'), Z('notgroschen-rechner'), Z('haushaltsbudget-rechner')]},
]
D['pick'] = None  # kein freigegebener Test
D['topics'] = [
    {'name': 'Lohn', 'icon': 'ic-gw.svg', 'items': [Z('brutto-netto-rechner'), Z('stundenlohn-ferienentschaedigung-rechner'), Z('ueberstunden-rechner'), Z('arbeitslosengeld-rechner')]},
    {'name': 'Vorsorge', 'icon': 'ic-save.svg', 'items': [Z('saeule-3a-rechner'), Z('altersvorsorge-rechner'), Z('sparziel-rechner'), Z('rendite-rechner-cagr')]},
    {'name': 'Familie & Leistungen', 'icon': 'ic-benefit.svg', 'items': [Z('mutterschaftsentschaedigung-rechner'), '/ch/benefits/', Z('arbeitslosengeld-rechner'), Z('haushaltsbudget-rechner')]},
    {'name': 'Geld im Griff', 'icon': 'ic-money.svg', 'items': [Z('haushaltsbudget-rechner'), Z('schuldenabbau-rechner'), Z('notgroschen-rechner'), Z('vermoegen-berechnen')]},
    {'name': 'Einkaufen & Reisen', 'icon': 'ic-tools.svg', 'items': [Z('rabatt-rechner'), Z('mwst-rechner'), Z('waehrungsrechner'), Z('auto-import-rechner')]},
]
D['flows'] = [
    {'title': 'Lohn verstehen', 'items': [Z('brutto-netto-rechner'), Z('stundenlohn-ferienentschaedigung-rechner'), Z('ueberstunden-rechner')]},
    {'title': 'Stelle verloren', 'items': [Z('arbeitslosengeld-rechner'), Z('notgroschen-rechner'), Z('haushaltsbudget-rechner')]},
    {'title': 'Nachwuchs', 'items': [Z('mutterschaftsentschaedigung-rechner'), '/ch/benefits/', Z('haushaltsbudget-rechner')]},
    {'title': 'Vorsorge aufbauen', 'items': [Z('saeule-3a-rechner'), Z('altersvorsorge-rechner'), Z('rendite-rechner-cagr')]},
    {'title': 'Sparen', 'items': [Z('notgroschen-rechner'), Z('sparziel-rechner'), Z('vermoegen-berechnen')]},
    {'title': 'Schulden abbauen', 'items': [Z('haushaltsbudget-rechner'), Z('schuldenabbau-rechner'), Z('vermoegen-berechnen')]},
    {'title': 'Wohnen', 'items': [Z('sparziel-rechner'), Z('mieten-oder-kaufen-rechner'), Z('vermoegen-berechnen')]},
    {'title': 'Einkaufen', 'items': [Z('rabatt-rechner'), Z('mwst-rechner'), Z('waehrungsrechner')]},
    {'title': 'Auto importieren', 'items': [Z('waehrungsrechner'), Z('auto-import-rechner'), Z('mwst-rechner')]},
    {'title': 'Ferien planen', 'items': [Z('feiertage-2027'), Z('tage-rechner'), Z('waehrungsrechner')]},
]

# ------------------------------------------------------------------ 화면 글자 (독일 틀 → 스위스)
S = swiss(copy.deepcopy(B['s']))
S.update({
    'search_main_ph': 'z. B. Brutto-Netto, Säule 3a',
    'main_h1_html': '<em>Rechner</em> für die Schweiz 2026',
    'main_lead': 'Lohn, AHV, Säule 3a, MWST und Sozialversicherungen – kostenlos, ohne Anmeldung, auch auf dem Handy.',
    'cnt_exams': 'Prüfungen zum Auswerten',
    'mo_f1a': 'Bruttolohn (CHF)', 'mo_f1a_v': 6500, 'mo_f1b': 'Jahr',
    'sec_cat_sd': 'Alle Kategorien für die Schweiz',
    'about': 'Rechner nach den amtlichen Regeln und Werten in der Schweiz (AHV/IV/EO, ALV, BVG, Säule 3a und MWST der ESTV). Die Berechnung läuft auf Ihrem Gerät, eine Anmeldung ist nicht nötig.',
    'uses_default': ['Schnell auf dem Handy rechnen', 'Speichern und später vergleichen'],
    'faq': [
        ['Sind die Rechner kostenlos?', 'Ja. Alle Rechner sind kostenlos und ohne Anmeldung nutzbar.'],
        ['Werden meine Eingaben irgendwohin gesendet?', 'Nein. Die Berechnung läuft direkt in Ihrem Browser.'],
        ['Woher stammen Regeln und Werte?', 'Aus den amtlichen Quellen, die unten auf jeder Seite genannt sind – zum Beispiel AHV/IV, die Eidgenössische Steuerverwaltung (ESTV), das SECO und das Bundesamt für Statistik.'],
        ['Ersetzt das Ergebnis eine Beratung?', 'Nein. Die Werte sind Schätzungen zur Orientierung und keine Steuer- oder Rechtsberatung. Prüfen Sie im Zweifel bei der zuständigen Stelle Ihres Kantons, Ihrer Ausgleichskasse oder Ihrer Pensionskasse nach.'],
        ['Wie merke ich mir einen Rechner?', 'Tippen Sie auf ☆ Merken. Der Rechner erscheint dann unter «Meine gemerkten Rechner» auf diesem Gerät.'],
        ['Ich habe einen Fehler gefunden. Wie melde ich ihn?', 'Über die Seite «Fehler melden» unten auf jeder Seite. Wir korrigieren so schnell wie möglich.'],
    ],
    'share_text': 'Schau dir diesen Rechner an:',
    # Titel der Kategorieseiten ohne das Wort «Rechner»: «Arbeit & Lohn: Werkzeuge 2026»
    'cat_title_n': 'Werkzeuge',
})
S['share_names'] = {'whatsapp': 'WhatsApp', 'facebook': 'Facebook', 'x': 'X', 'telegram': 'Telegram', 'instagram': 'Instagram',
                    'email': 'E-Mail', 'sms': 'SMS', 'fav': '☆ Merkliste', 'copy': 'Link kopieren'}
D['s'] = S

# ------------------------------------------------------------------ 시험 글자 (EMS — 지금은 '준비 중')
E = swiss(copy.deepcopy(B['exam']))
for k in ('notes', 'names', 'orgs', 'pick'):
    E.pop(k, None)
E.update({
    'home_h1_html': 'Prüfungen & Studium: <b>EMS und Numerus clausus</b>',
    'home_lead': 'Eignungstest für das Medizinstudium (EMS) von swissuniversities und dem ZTD der Universität Freiburg: Die Auswertung ist in Vorbereitung. '
                 'Wir schalten sie erst frei, wenn eine amtliche Testversion mit amtlichen Lösungen frei zugänglich ist und wir jede Antwort damit abgeglichen haben.',
    'search_ph': 'Prüfung suchen: EMS',
    'rows': [['Eignungstest Medizin', 'group:vestibular'], ['Direkt zu', 'links']],
    'subjects': [],
    'links': [],
    'result_link': '',
    'groups': {'vestibular': 'Eignungstest Medizin', 'outro': 'Weitere Prüfungen', 'licenca': 'Weitere Prüfungen', 'servidor': 'Weitere Prüfungen'},
    'tabs': ['Eignungstest Medizin', 'Alle'],
    'tabs_all': 'Alle',
    'names': {'ems': 'Eignungstest für das Medizinstudium (EMS)'},
    'orgs': {'ems': 'ZTD Universität Freiburg · swissuniversities'},
    'abbr': {'ems': 'EMS'},
    'notes': {'ems': 'Eintägiger Eignungstest bei Numerus clausus für Human-, Zahn- und Veterinärmedizin sowie Chiropraktik. Die Testaufgaben werden nicht frei veröffentlicht; '
                     'die Auswertung öffnet erst, wenn eine amtliche Testversion mit amtlichen Lösungen frei zugänglich und geprüft ist.'},
    'about': 'Wir sammeln amtliche Prüfungen, deren Aufgaben und Lösungen die zuständigen Stellen frei veröffentlichen, und gleichen jede Lösung ab. '
             'Sie kreuzen Ihre Antworten im Browser an, ohne Anmeldung, und sehen sofort, wie viele richtig sind. Über die Zulassung zum Medizinstudium entscheiden allein die Hochschulen und swissuniversities.',
    't_home_title': '{cat}: EMS, Numerus clausus | {site}',
    'faq': [
        ['Woher stammt der Lösungsschlüssel?', 'Aus den amtlichen Lösungen, die {org} veröffentlicht hat.'],
        ['Kann ich auch nur einen Teil auswerten?', 'Ja. Sie können jederzeit «Abgeben» wählen; nicht angekreuzte Fragen zählen dann als leer.'],
        ['Gibt es verschiedene Testversionen?', 'Ja. Wählen Sie die Version in der Liste – jede Version hat ihre eigenen Lösungen.'],
        ['Sagt mir das Ergebnis, ob ich einen Studienplatz bekomme?', 'Nein. Sie sehen die Zahl der richtigen Antworten. Über die Zulassung entscheiden allein die Hochschulen und swissuniversities.'],
    ],
    't_faq_score_q': 'Wie wird der {ex} bewertet?',
    't_years_q': 'Welche Jahre des {ex} gibt es hier?',
    't_about_ex': 'Über den {ex}',
    'r_dec': ',',
    'side_upcoming': '📅 Nächste Termine',
    'side_upcoming_sm': '· amtliche Termine',
    'solve_slug': 'auswerten.html',
    'essay_slug': 'aufsatz.html',
    # Anmeldung bei swissuniversities für das Studienjahr 2027/28: «Anfang Dezember bis 15. Februar» (Universität Zürich).
    # Das Testdatum 2027 lassen wir weg: die Quellen nennen unterschiedliche Tage (7. bzw. «voraussichtlich» 9. Juli 2027).
    'upcoming': [{'name': 'Anmeldung Medizinstudium', 'what': 'bei swissuniversities (Studienjahr 2027/28)', 'date': '2027-02-15',
                  'src': 'https://www.uzh.ch/cmsssl/de/studies/application/medicine/bachelor.html'}],
})
D['exam'] = E

# ------------------------------------------------------------------ Kontrolle: kein Koreanisch, kein ß, keine Wörter aus Deutschland / Portugiesisch
txt = json.dumps({k: v for k, v in D.items() if k not in ('_note', 'src_sub')}, ensure_ascii=False)
assert not re.search(r'[\uac00-\ud7a3]', txt), 'Korean in data'
assert 'ß' not in txt, 'ß in data: ' + txt[txt.find('ß') - 40:txt.find('ß') + 10]
assert '„' not in txt and '“' not in txt, 'German quotes'
bad = [w for w in ('Calculadora', 'Gabarito', 'caderno', 'provas', 'Mais ▾', 'Todas', 'Deutschland', 'Heilpraktiker', 'Abitur', 'Gesundheitsamt',
                   'Kultusminister', 'EStG', 'ELSTER', 'Finanzamt', 'Rentenversicherung', 'Bundesagentur', 'Kindergeld', 'Elterngeld', 'Minijob',
                   'Kfz', 'Gehalt', 'Urlaub', 'Tagesgeld', 'Dispo', 'Kaltmiete', 'Baufinanzierung', 'Grunderwerb', 'MwSt', '€', 'Euro')
       if w in txt]
assert not bad, bad
# alle Adressen der Kacheln/Themen/Abläufe liegen in /ch/
for grp in (D['seasons'], D['topics'], D['flows']):
    for g in grp:
        assert all(u.startswith('/ch/') for u in g['items']), g
ART = '/home/claude/_site/assets/art'
if os.path.isdir(ART):
    for ic_ in [c['icon'] for c in D['categories']] + [t['icon'] for t in D['topics']]:
        assert os.path.exists(os.path.join(ART, ic_)), ic_
SITE = '/home/claude/_site'
if os.path.isdir(os.path.join(SITE, 'ch')):
    for u in list(D['overrides']) + list(D['label_names']):
        fp = os.path.join(SITE, u.lstrip('/') + ('index.html' if u.endswith('/') else ''))
        assert os.path.exists(fp), u
    for u, subs in D['src_sub'].items():  # jede Ersetzung muss im Original vorkommen
        s = open(os.path.join(SITE, u.lstrip('/') + ('index.html' if u.endswith('/') else '')), encoding='utf-8').read()
        for a, b in subs:
            assert a in s, (u, a)
out = os.path.join(HERE, 'ch.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(txt))
