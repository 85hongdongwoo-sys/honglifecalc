"""오스트리아(/at/) 나라 데이터 만들기 (2026-12-24) — 독일 파일(de.json, 독일어 틀)을 틀로 읽어 오스트리아 독일어로 바꿔 at.json 을 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_at.py
- /at/ 페이지는 모두 독일어(html lang="de-AT", 22쪽) — 그래서 exclude 없음.
- 오스트리아 독일어: ß 그대로, 낱말 Gehalt·Lohnsteuer·Sozialversicherung·ÖGK·13./14. Gehalt·Pendlerpauschale·Abfertigung·Pension·Jänner·Fenstertag·Matura.
- 숫자 € 2.000,16 (천 단위 마침표, 소수점 쉼표, € 앞), 날짜 DD.MM.YYYY.
- 엔진이 /at/ 만 읽으므로 기존 첫 화면의 독일(/de/) 계산기 링크는 분야에 안 들어감.
- 시험: build/exams/at/ (MedAT, Zentralmatura 3과목) 은 ready.json 에 없음 → '준비 중'."""
import copy, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'de.json'), encoding='utf-8'))
Z = lambda f: '/at/%s.html' % f  # noqa

# ------------------------------------------------------------------ 공식 기관 (첫 화면 주소만 — 지시한 6곳)
BMF = ['Bundesministerium für Finanzen (BMF)', 'https://www.bmf.gv.at/']
OEGV = ['oesterreich.gv.at – Amtshelfer', 'https://www.oesterreich.gv.at/']
SV = ['Österreichische Sozialversicherung', 'https://www.sozialversicherung.at/']
OENB = ['Oesterreichische Nationalbank (OeNB)', 'https://www.oenb.at/']
STAT = ['Statistik Austria', 'https://www.statistik.at/']
MAT = ['matura.gv.at – Zentralmatura (SRDP)', 'https://www.matura.gv.at/']

D = {
    '_note': 'Österreich (/at/, html lang de-AT). Erzeugt von data/_make_at.py — im Skript ändern, nicht in dieser Datei',
    'cc': 'at', 'lang': 'de-AT', 'country': 'Österreich', 'flag': '🇦🇹', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'de-AT',
    'cat_dir': 'kategorie', 'exam_dir': 'pruefungen', 'notices_slug': 'hinweise.html', 'faq_slug': 'fragen.html',
    # Datum 24.12.2026 (Seitenleiste, Hinweise), Prüfungsdaten gleich
    'date_sep': '.', 'date_fmt': '{dd}.{mm}.{y}', 'notices_date_local': True,
    'thousands_sep': '.',
    'label_inline_fix': True,
    'bar': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'car', 'tools', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'health': '/en/health/', 'baby': '/en/health/', 'math': '/en/math/', 'sci': '/en/science/',
                'tech': '/en/tech/', 'conv': '/en/convert/', 'games': '/en/sports/', 'ai': '/en/ai/', 'stock': '/en/money/'},
    # Reihenfolge laut Auftrag: WhatsApp → Facebook → X → Link kopieren
    'share': ['whatsapp', 'facebook', 'x', 'copy'],
    'visitors_api': None,
    'news': [],
    'cards': {},
    'medical_cats': ['health', 'baby'],
    'medical_note': 'Ergebnis zur Information. Ersetzt keine Untersuchung oder Beratung durch eine Ärztin, einen Arzt oder andere Gesundheitsberufe.',
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'car', 'stock'],
    'legal_note': 'Unverbindliche Schätzung ohne Gewähr – keine Steuer-, Rechts- oder Anlageberatung. Prüfen Sie im Zweifel beim Finanzamt Österreich, bei der ÖGK bzw. Ihrem Sozialversicherungsträger, beim AMS oder bei Ihrer Bank nach.',
}

# ------------------------------------------------------------------ Zuordnung (/at/ 21 Rechner + Förderungen, alle direkt)
D['rules'] = [['/at/benefits/', 'benefits'], ['/at/pruefungen/', 'exam']]
D['example_prefixes'] = []
OV = {
    'gw': ['brutto-netto-rechner', 'ueberstunden-rechner', 'abfertigung-rechner'],
    'tax': ['umsatzsteuer-rechner', 'pendlerpauschale-rechner'],
    'benefits': ['familienbonus-plus-rechner'],
    'estate': ['grunderwerbsteuer-rechner', 'mieten-oder-kaufen-rechner'],
    'save': ['altersvorsorge-rechner', 'sparziel-rechner', 'notgroschen-rechner'],
    'money': ['haushaltsbudget-rechner', 'schuldenabbau-rechner', 'vermoegen-berechnen'],
    'car': ['motorbezogene-versicherungssteuer-rechner'],
    'tools': ['waehrungsrechner', 'rabatt-rechner', 'tage-rechner', 'feiertage-2027'],
    'stock': ['rendite-rechner-cagr'],
}
D['overrides'] = {Z(f): cid for cid, fs in OV.items() for f in fs}
D['overrides']['/at/benefits/'] = 'benefits'

# Kurznamen für Karten und Listen — ohne das Wort «Rechner», so wie gesucht wird
D['label_names'] = {
    Z('brutto-netto-rechner'): 'Brutto-Netto 2026 mit 13./14. Gehalt',
    Z('ueberstunden-rechner'): 'Überstunden: 50 % und 100 % Zuschlag',
    Z('abfertigung-rechner'): 'Abfertigung Alt und Neu 2026',
    Z('umsatzsteuer-rechner'): 'Umsatzsteuer: netto und brutto',
    Z('pendlerpauschale-rechner'): 'Pendlerpauschale und Pendlereuro 2026',
    Z('familienbonus-plus-rechner'): 'Familienbonus Plus pro Kind',
    '/at/benefits/': 'Förderungen und Leistungen im Überblick',
    Z('grunderwerbsteuer-rechner'): 'Grunderwerbsteuer und Grundbuch',
    Z('mieten-oder-kaufen-rechner'): 'Mieten oder kaufen?',
    Z('altersvorsorge-rechner'): 'Pensionslücke und Vorsorge',
    Z('sparziel-rechner'): 'Sparziel: monatliche Sparrate',
    Z('notgroschen-rechner'): 'Notgroschen: wie viel Reserve?',
    Z('haushaltsbudget-rechner'): 'Budget 50/30/20',
    Z('schuldenabbau-rechner'): 'Wann bin ich schuldenfrei?',
    Z('vermoegen-berechnen'): 'Nettovermögen',
    Z('motorbezogene-versicherungssteuer-rechner'): 'Motorbezogene Versicherungssteuer 2026',
    Z('waehrungsrechner'): 'Euro umrechnen',
    Z('rabatt-rechner'): 'Preis nach Rabatt',
    Z('tage-rechner'): 'Tage zwischen zwei Daten',
    Z('feiertage-2027'): 'Feiertage 2027 und Fenstertage',
    Z('rendite-rechner-cagr'): 'Jährliche Rendite (CAGR)',
}

# Feiertage: englische Zweitnamen (aus den Feiertagsdaten) weg, Bundesländer statt Nummern (ISO 3166-2:AT 1–9)
EN_HOL = ["New Year&#x27;s Day", 'Epiphany', "Saint Joseph&#x27;s Day", 'Easter Sunday', 'Easter Monday', 'National Holiday',
          "Saint Florian&#x27;s Day", 'Ascension Day', 'Pentecost', 'Whit Monday', 'Corpus Christi', 'Assumption Day',
          "Saint Rupert&#x27;s Day", "All Saints&#x27; Day", "Saint Martin&#x27;s Day", "Saint Leopold&#x27;s Day",
          'Immaculate Conception', 'Christmas Day', "St. Stephen&#x27;s Day"]
REG = [['regional: 2, 6, 7, 8', 'regional: Kärnten, Steiermark, Tirol, Vorarlberg'], ['regional: 3, 9', 'regional: Niederösterreich, Wien'],
       ['regional: 4', 'regional: Oberösterreich'], ['regional: 5', 'regional: Salzburg'], ['regional: 1', 'regional: Burgenland']]

# Wörter aus Deutschland in alten Seiten → österreichisch (src_sub, vor dem Einlesen auf das Original angewendet)
D['src_sub'] = {
    # deutsches Steuerrecht (Sparerpauschbetrag 1.000 €) stand auf der österreichischen Seite → KESt (ohne Zahl)
    Z('sparziel-rechner'): [['Zinsen über dem Sparerpauschbetrag (1.000 €) sind steuerpflichtig.',
                             'Zinsen auf Sparguthaben unterliegen in Österreich der Kapitalertragsteuer (KESt), die die Bank direkt einbehält.']],
    Z('notgroschen-rechner'): [['Der Notgroschen gehört aufs Tagesgeldkonto.', 'Der Notgroschen gehört auf ein täglich fälliges Sparkonto.']],
    Z('vermoegen-berechnen'): [['Konten und Tagesgeld (€)', 'Konten und Sparbücher (€)'], ['Restschuld Baufinanzierung (€)', 'Restschuld Wohnkredit (€)'],
                               ['Dispo und Kreditkarten (€)', 'Kontoüberziehung und Kreditkarten (€)']],
    Z('schuldenabbau-rechner'): [['Rückzahlung von Dispo, Kreditkarte oder Ratenkredit', 'Rückzahlung von Kontoüberziehung, Kreditkarte oder Ratenkredit'],
                                 ['Dispozinsen liegen oft über 10 %.', 'Überziehungszinsen liegen oft über 10 %.']],
    Z('mieten-oder-kaufen-rechner'): [['Kaufpreis, Eigenkapital, Bauzins, vergleichbare Kaltmiete und Anlagedauer eingeben.',
                                       'Kaufpreis, Eigenkapital, Kreditzins, vergleichbare Nettomiete und Anlagedauer eingeben.'],
                                      ['Bauzins (%)', 'Kreditzins (%)'],
                                      ['Kaufnebenkosten (Grunderwerbsteuer, Notar, Makler)', 'Kaufnebenkosten (Grunderwerbsteuer, Grundbuchseintragung, Notar, Makler)']],
    Z('altersvorsorge-rechner'): [['Rentenlücke', 'Pensionslücke'], ['gesetzliche Rente', 'gesetzliche Pension'], ['für die Rente', 'für die Pension']],
    Z('rabatt-rechner'): [['Aufschlag Mehrwertsteuer (%, nur bei Nettopreisen)', 'Aufschlag Umsatzsteuer (%, nur bei Nettopreisen)']],
    Z('feiertage-2027'): [['<small>%s</small>' % e, ''] for e in EN_HOL] + REG + [['Januar', 'Jänner'], ['je nach Bundesland bzw. Kanton', 'je nach Bundesland']],
    # Handy 390 px: langes Wort als Zeilenbeschriftung der gestapelten Tabelle wurde rechts abgeschnitten → Leerzeichen + weicher Trennstrich
    Z('familienbonus-plus-rechner'): [['data-l="Alleinverdiener-/Alleinerzieherabsetzbetrag"', 'data-l="Alleinverdiener-/ Alleinerzieher\u00adabsetzbetrag"']],
    '/at/benefits/': [['<option value="old">Rente</option>', '<option value="old">Pension</option>']],
    # alte Liste «Alle Rechner» auf der Startseite (bleibt erhalten)
    '/at/': [['Sparen &amp; Rente', 'Sparen &amp; Pension']],
}

FOLDS_DEFAULT = [['Steuern', [BMF]], ['Sozialversicherung', [SV]], ['Behörden', [OEGV]]]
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
    cat('gw', 'arbeit-und-gehalt', 'Arbeit & Gehalt', 'local',
        'Brutto-Netto mit Sozialversicherung und Lohnsteuer, 13./14. Gehalt, Überstundenzuschläge und Abfertigung für 2026.',
        'Rechner rund um Ihr Gehalt in Österreich: vom Brutto zum Netto nach Sozialversicherung und Lohnsteuer, mit den Sonderzahlungen (13. und 14. Gehalt), '
        'die Überstunden mit 50 % und 100 % Zuschlag sowie die Abfertigung Alt und Neu. Die Werte gelten für 2026 und werden für 2027 aktualisiert, sobald sie veröffentlicht sind.',
        'Brutto-Netto, Abfertigung',
        [['Brutto-Netto', 'brutto-netto'], ['Überstunden', 'ueberstunden'], ['Abfertigung', 'abfertigung']], [],
        [['Sozialversicherung', [SV]], ['Steuern', [BMF]], ['Behörden', [OEGV]]]),
    cat('tax', 'steuern-und-abgaben', 'Steuern & Abgaben', 'local',
        'Umsatzsteuer hinzurechnen und herausrechnen, Pendlerpauschale und Pendlereuro für die Arbeitnehmerveranlagung.',
        'Rechner zu Steuern in Österreich: die Umsatzsteuer (USt) zu einem Nettobetrag hinzurechnen oder aus einem Bruttobetrag herausrechnen und das Pendlerpauschale mit dem Pendlereuro für die Arbeitnehmerveranlagung. '
        'Die Grunderwerbsteuer finden Sie unter „Wohnen & Eigentum“, den Familienbonus Plus unter „Familie & Leistungen“ und die motorbezogene Versicherungssteuer unter „Auto & Verkehr“.',
        'Umsatzsteuer, Pendlerpauschale',
        [['Umsatzsteuer', 'umsatzsteuer'], ['Pendlerpauschale', 'pendler']], [],
        [['Steuern', [BMF]], ['Behörden', [OEGV]], ['Statistik', [STAT]]]),
    cat('benefits', 'familie-und-leistungen', 'Familie & Leistungen', 'local',
        'Familienbonus Plus pro Kind sowie Familienbeihilfe, Kinderbetreuungsgeld, Wochengeld, Arbeitslosengeld und Pension im Überblick.',
        'Rechner und Überblick zu Familienleistungen und staatlichen Leistungen in Österreich: der Familienbonus Plus pro Kind mit Aufteilung zwischen den Eltern, '
        'dazu Familienbeihilfe, Kinderabsetzbetrag, Kinderbetreuungsgeld, Wochengeld, Arbeitslosengeld des AMS, Wohnbeihilfe und die Alterspension. '
        'Maßgeblich sind immer das Finanzamt Österreich, die ÖGK, das AMS und die Stellen Ihres Bundeslandes.',
        'Familienbonus, Familienbeihilfe',
        [['Familienbonus Plus', 'familienbonus'], ['Leistungen', 'benefits']], [],
        [['Behörden', [OEGV]], ['Steuern', [BMF]], ['Sozialversicherung', [SV]]]),
    cat('estate', 'wohnen-und-eigentum', 'Wohnen & Eigentum', 'local',
        'Grunderwerbsteuer mit Grundbuchseintragung und Pfandrecht, dazu: mieten oder kaufen?',
        'Rechner für Wohnungs- und Hauskauf in Österreich: Grunderwerbsteuer, Eintragungsgebühr für das Grundbuch und Pfandrechtseintragung auf den Kaufpreis, '
        'sowie der Vergleich zwischen Eigentum mit Wohnkredit und Miete mit angelegtem Eigenkapital.',
        'Grunderwerbsteuer',
        [['Grunderwerbsteuer', 'grunderwerb'], ['Mieten oder kaufen', 'mieten']], [],
        [['Steuern', [BMF]], ['Zinsen', [OENB]], ['Statistik', [STAT]]]),
    cat('save', 'sparen-und-pension', 'Sparen & Pension', 'local',
        'Pensionslücke neben der gesetzlichen Pension, Sparziel und Notgroschen.',
        'Rechner fürs Sparen und die Vorsorge: wie viel Vermögen Sie für die Lücke neben der gesetzlichen Pension brauchen, '
        'welche monatliche Sparrate ein Sparziel erreicht und wie hoch der Notgroschen sein sollte.',
        'Pension, Sparziel',
        [['Pension', 'altersvorsorge'], ['Sparen', 'sparziel|notgroschen']], [],
        [['Pension', [SV]], ['Zinsen', [OENB]], ['Behörden', [OEGV]]]),
    cat('money', 'budget-und-schulden', 'Budget & Schulden', 'local',
        'Haushaltsbudget nach 50/30/20, Schulden abbauen und Nettovermögen.',
        'Rechner für das Haushaltsbudget nach der 50/30/20-Regel, für den Abbau von Kontoüberziehung, Kreditkarten- und Ratenkreditschulden und für das eigene Nettovermögen.',
        'Budget, Schulden',
        [['Budget', 'budget'], ['Schulden', 'schulden'], ['Vermögen', 'vermoegen']], [],
        [['Preise', [STAT]], ['Zinsen', [OENB]], ['Behörden', [OEGV]]]),
    cat('car', 'auto-und-verkehr', 'Auto & Verkehr', 'local',
        'Motorbezogene Versicherungssteuer für Pkw, Plug-in-Hybride und Elektroautos.',
        'Was kostet die motorbezogene Versicherungssteuer für Ihr Auto? Berechnung nach Leistung und CO2-Ausstoß (WLTP) bzw. bei Elektroautos nach Dauerleistung und Eigengewicht, monatlich und jährlich.',
        'Versicherungssteuer',
        [['Versicherungssteuer', 'versicherungssteuer']], [],
        [['Steuern', [BMF]], ['Statistik', [STAT]], ['Behörden', [OEGV]]]),
    cat('tools', 'alltagshelfer', 'Alltagshelfer', 'local',
        'Euro umrechnen, Preis nach Rabatt, Tage zwischen zwei Daten und Feiertage 2027 mit Fenstertagen.',
        'Praktische Rechner für jeden Tag: Euro mit den Referenzkursen in andere Währungen umrechnen, den Preis nach Rabatt, die Tage und Werktage zwischen zwei Daten '
        'sowie die Feiertage 2027 in Österreich mit Fenstertagen und langen Wochenenden.',
        'Euro, Rabatt, Feiertage',
        [['Währung', 'waehrung'], ['Einkaufen', 'rabatt'], ['Datum & Feiertage', 'tage|feiertage']], [],
        [['Wechselkurse', [OENB]], ['Behörden', [OEGV]], ['Statistik', [STAT]]]),
    cat('exam', 'matura-und-studium', 'Matura & Studium', 'local',
        'Zentralmatura (SRDP) in Deutsch, Englisch und Mathematik (AHS) sowie MedAT: Auswertung in Vorbereitung.',
        'Hier sammeln wir amtliche Prüfungen zum Auswerten. Die Aufgaben der standardisierten Reife- und Diplomprüfung (SRDP, „Zentralmatura“) an AHS und BHS '
        'veröffentlicht das Bildungsministerium mit den Korrekturheften. Wir schalten einen Termin erst frei, wenn wir jede Lösung mit dem amtlichen Korrekturheft abgeglichen haben. '
        'Die Aufgaben des Aufnahmetests für das Medizinstudium (MedAT) werden nicht veröffentlicht.',
        'Zentralmatura, MedAT', [], [],
        [['Zentralmatura', [MAT]], ['Behörden', [OEGV]], ['Statistik', [STAT]]], exam=True),
    cat('stock', 'rendite-und-anlagen', 'Rendite & Anlagen', 'common',
        'Durchschnittliche jährliche Rendite (CAGR) einer Geldanlage.',
        'Rechner für Geldanlagen: die durchschnittliche jährliche Rendite (CAGR) aus Anfangs- und Endwert. Vergangene Renditen sind keine Garantie für die Zukunft.',
        'Rendite, CAGR', [], [],
        [['Zinsen', [OENB]], ['Statistik', [STAT]], ['Steuern', [BMF]]]),
    cat('health', 'gesundheit', 'Gesundheit', 'common', 'BMI, Kalorien, Schlaf und Sport.',
        'Rechner zu Gesundheit und Sport. Die Ergebnisse dienen der Information und ersetzen keinen ärztlichen Rat.', 'BMI, Kalorien'),
    cat('baby', 'schwangerschaft-und-kinder', 'Schwangerschaft & Kinder', 'common', 'Geburtstermin, Eisprung und Rechner für Babys und Kinder.',
        'Rechner für Schwangerschaft und die ersten Jahre mit Kind. Die Ergebnisse ersetzen keine ärztliche Begleitung.', 'Geburtstermin'),
    cat('math', 'mathe-und-statistik', 'Mathe & Statistik', 'common', 'Prozente, Brüche, Geometrie, Gleichungen und Statistik.',
        'Rechner für Mathematik und Statistik – mit dem Rechenweg.', 'Prozent, Schlussrechnung'),
    cat('sci', 'naturwissenschaft', 'Naturwissenschaft', 'common', 'Physik und Chemie: ohmsches Gesetz, Dichte, Kraft und mehr.',
        'Rechner für Physik und Chemie mit den Formeln zum Nachvollziehen.', 'Ohmsches Gesetz'),
    cat('tech', 'it-und-technik', 'IT & Technik', 'common', 'Bytes umrechnen, Passwörter erzeugen und mehr.',
        'Werkzeuge für IT und Technik.', 'Byte, Passwort'),
    cat('conv', 'einheiten-umrechnen', 'Einheiten umrechnen', 'common', 'Längen, Gewicht, Temperatur und Größen umrechnen.',
        'Umrechner für Maße und Einheiten im Alltag.', 'Zoll in cm'),
    cat('games', 'spiele-und-sport', 'Spiele & Sport', 'common', 'Kleine Spiele und Sportstatistik im Browser.',
        'Kleine Spiele und Sportrechner, die direkt im Browser laufen – ohne Installation.', 'Spiele'),
    cat('ai', 'ki-und-unternehmen', 'KI & Unternehmen', 'common', 'Kosten von KI-Werkzeugen und Rechnungen für Unternehmen.',
        'Rechner zu Kosten von künstlicher Intelligenz und für Unternehmen.', 'KI'),
]

# ------------------------------------------------------------------ Startseite
SD = 'Was jetzt am häufigsten gesucht wird'
D['seasons'] = [
    {'months': [12, 1, 2], 'title': 'Jahreswechsel · neue Werte 2027 und Feiertage', 'sd': SD,
     'items': [Z('brutto-netto-rechner'), Z('feiertage-2027'), Z('pendlerpauschale-rechner'), Z('familienbonus-plus-rechner')]},
    {'months': [3, 4, 5], 'title': 'Frühling · Arbeitnehmerveranlagung', 'sd': SD,
     'items': [Z('pendlerpauschale-rechner'), Z('familienbonus-plus-rechner'), Z('umsatzsteuer-rechner'), Z('sparziel-rechner')]},
    {'months': [6, 7, 8], 'title': 'Sommer · Urlaubsgeld und Reisen', 'sd': SD,
     'items': [Z('brutto-netto-rechner'), Z('waehrungsrechner'), Z('feiertage-2027'), Z('tage-rechner')]},
    {'months': [9, 10, 11], 'title': 'Herbst · Weihnachtsgeld und Budget', 'sd': SD,
     'items': [Z('brutto-netto-rechner'), Z('haushaltsbudget-rechner'), Z('notgroschen-rechner'), Z('altersvorsorge-rechner')]},
]
D['pick'] = None  # keine freigegebene Prüfung
D['topics'] = [
    {'name': 'Gehalt', 'icon': 'ic-gw.svg', 'items': [Z('brutto-netto-rechner'), Z('ueberstunden-rechner'), Z('abfertigung-rechner'), Z('pendlerpauschale-rechner')]},
    {'name': 'Familie', 'icon': 'ic-benefit.svg', 'items': [Z('familienbonus-plus-rechner'), '/at/benefits/', Z('haushaltsbudget-rechner'), Z('brutto-netto-rechner')]},
    {'name': 'Wohnen', 'icon': 'ic-estate.svg', 'items': [Z('grunderwerbsteuer-rechner'), Z('mieten-oder-kaufen-rechner'), Z('sparziel-rechner'), Z('vermoegen-berechnen')]},
    {'name': 'Geld im Griff', 'icon': 'ic-money.svg', 'items': [Z('haushaltsbudget-rechner'), Z('schuldenabbau-rechner'), Z('notgroschen-rechner'), Z('vermoegen-berechnen')]},
    {'name': 'Vorsorge', 'icon': 'ic-save.svg', 'items': [Z('altersvorsorge-rechner'), Z('sparziel-rechner'), Z('rendite-rechner-cagr'), Z('notgroschen-rechner')]},
    {'name': 'Einkaufen & Reisen', 'icon': 'ic-tools.svg', 'items': [Z('rabatt-rechner'), Z('umsatzsteuer-rechner'), Z('waehrungsrechner'), Z('feiertage-2027')]},
]
D['flows'] = [
    {'title': 'Gehalt verstehen', 'items': [Z('brutto-netto-rechner'), Z('ueberstunden-rechner'), Z('pendlerpauschale-rechner')]},
    {'title': 'Job wechseln', 'items': [Z('abfertigung-rechner'), Z('notgroschen-rechner'), Z('haushaltsbudget-rechner')]},
    {'title': 'Familie', 'items': [Z('familienbonus-plus-rechner'), '/at/benefits/', Z('haushaltsbudget-rechner')]},
    {'title': 'Steuern sparen', 'items': [Z('pendlerpauschale-rechner'), Z('familienbonus-plus-rechner'), Z('umsatzsteuer-rechner')]},
    {'title': 'Wohnung kaufen', 'items': [Z('sparziel-rechner'), Z('grunderwerbsteuer-rechner'), Z('mieten-oder-kaufen-rechner')]},
    {'title': 'Vorsorge aufbauen', 'items': [Z('altersvorsorge-rechner'), Z('sparziel-rechner'), Z('rendite-rechner-cagr')]},
    {'title': 'Schulden abbauen', 'items': [Z('haushaltsbudget-rechner'), Z('schuldenabbau-rechner'), Z('vermoegen-berechnen')]},
    {'title': 'Auto', 'items': [Z('motorbezogene-versicherungssteuer-rechner'), Z('pendlerpauschale-rechner'), Z('haushaltsbudget-rechner')]},
    {'title': 'Einkaufen', 'items': [Z('rabatt-rechner'), Z('umsatzsteuer-rechner'), Z('waehrungsrechner')]},
    {'title': 'Urlaub planen', 'items': [Z('feiertage-2027'), Z('tage-rechner'), Z('waehrungsrechner')]},
]

# ------------------------------------------------------------------ Bildschirmtexte (deutscher Rahmen → Österreich)
S = copy.deepcopy(B['s'])
S.update({
    'search_main_ph': 'z. B. Brutto-Netto, Abfertigung',
    'main_h1_html': '<em>Rechner</em> für Österreich 2026',
    'main_lead': 'Gehalt, Lohnsteuer, Sozialversicherung, Familienbonus Plus und Abfertigung – kostenlos, ohne Anmeldung, auch auf dem Handy.',
    'cnt_exams': 'Prüfungen zum Auswerten',
    'mo_f1a': 'Bruttogehalt (€)', 'mo_f1a_v': 3500, 'mo_f1b': 'Jahr',
    'sec_cat_sd': 'Alle Kategorien für Österreich',
    'about': 'Rechner nach den amtlichen Regeln und Werten in Österreich (Lohnsteuer nach dem Einkommensteuergesetz, Sozialversicherung, Familienbonus Plus, Pendlerpauschale und Grunderwerbsteuer). Die Berechnung läuft auf Ihrem Gerät, eine Anmeldung ist nicht nötig.',
    'uses_default': ['Schnell auf dem Handy rechnen', 'Speichern und später vergleichen'],
    'faq': [
        ['Sind die Rechner kostenlos?', 'Ja. Alle Rechner sind kostenlos und ohne Anmeldung nutzbar.'],
        ['Werden meine Eingaben irgendwohin gesendet?', 'Nein. Die Berechnung läuft direkt in Ihrem Browser.'],
        ['Woher stammen Regeln und Werte?', 'Aus den amtlichen Quellen, die unten auf jeder Seite genannt sind – zum Beispiel oesterreich.gv.at, das Bundesministerium für Finanzen (BMF), die Österreichische Gesundheitskasse (ÖGK) und das AMS.'],
        ['Ersetzt das Ergebnis eine Beratung?', 'Nein. Die Werte sind Schätzungen zur Orientierung und keine Steuer- oder Rechtsberatung. Prüfen Sie im Zweifel beim Finanzamt Österreich, bei Ihrem Sozialversicherungsträger oder beim AMS nach.'],
        ['Wie merke ich mir einen Rechner?', 'Tippen Sie auf ☆ Merken. Der Rechner erscheint dann unter „Meine gemerkten Rechner“ auf diesem Gerät.'],
        ['Ich habe einen Fehler gefunden. Wie melde ich ihn?', 'Über die Seite „Fehler melden“ unten auf jeder Seite. Wir korrigieren so schnell wie möglich.'],
    ],
    'share_text': 'Schau dir diesen Rechner an:',
    # Titel der Kategorieseiten ohne das Wort „Rechner“: „Arbeit & Gehalt: online berechnen 2026“
    'cat_title_n': 'online berechnen',
})
S['share_names'] = {'whatsapp': 'WhatsApp', 'facebook': 'Facebook', 'x': 'X', 'telegram': 'Telegram', 'instagram': 'Instagram',
                    'email': 'E-Mail', 'sms': 'SMS', 'fav': '☆ Merkliste', 'copy': 'Link kopieren'}
D['s'] = S

# ------------------------------------------------------------------ Prüfungen (Zentralmatura, MedAT — derzeit „in Vorbereitung“)
E = copy.deepcopy(B['exam'])
for k in ('notes', 'names', 'orgs', 'pick'):
    E.pop(k, None)
E.update({
    'home_h1_html': 'Matura & Studium: <b>Zentralmatura (SRDP) und MedAT</b>',
    'home_lead': 'Standardisierte Reife- und Diplomprüfung (SRDP, „Zentralmatura“) in Deutsch, Englisch und Mathematik (AHS) sowie der Aufnahmetest Medizin (MedAT): Die Auswertung ist in Vorbereitung. '
                 'Wir schalten einen Termin erst frei, wenn wir jede Lösung mit dem amtlichen Korrekturheft des Bildungsministeriums abgeglichen haben.',
    'search_ph': 'Prüfung suchen: Zentralmatura, MedAT',
    'rows': [['Zentralmatura (SRDP)', 'group:matura'], ['Aufnahmetest Medizin', 'group:medizin'], ['Direkt zu', 'links']],
    'subjects': [],
    'links': [],
    'result_link': '',
    'groups': {'matura': 'Zentralmatura', 'medizin': 'Aufnahmetest Medizin', 'vestibular': 'Zentralmatura', 'outro': 'Zentralmatura'},
    'tabs': ['Zentralmatura', 'Aufnahmetest Medizin', 'Alle'],
    'tabs_all': 'Alle',
    'names': {'zentralmatura-deutsch': 'Zentralmatura Deutsch (SRDP)', 'zentralmatura-englisch': 'Zentralmatura Englisch (SRDP)',
              'zentralmatura-mathematik-ahs': 'Zentralmatura Mathematik AHS (SRDP)', 'medat': 'MedAT – Aufnahmetest Medizin'},
    'orgs': {'zentralmatura-deutsch': 'Bundesministerium für Bildung (BMB)', 'zentralmatura-englisch': 'Bundesministerium für Bildung (BMB)',
             'zentralmatura-mathematik-ahs': 'Bundesministerium für Bildung (BMB)', 'medat': 'Medizinische Universitäten Wien, Innsbruck, Graz und JKU Linz'},
    'abbr': {'zentralmatura-deutsch': 'SRDP', 'zentralmatura-englisch': 'SRDP', 'zentralmatura-mathematik-ahs': 'SRDP', 'medat': 'MedAT'},
    'full': {'zentralmatura-deutsch': 'standardisierte Reife- und Diplomprüfung', 'zentralmatura-englisch': 'standardisierte Reife- und Diplomprüfung',
             'zentralmatura-mathematik-ahs': 'standardisierte Reifeprüfung', 'medat': 'Aufnahmetest für das Medizinstudium'},
    'notes': {'zentralmatura-deutsch': 'Schreibaufgaben, beurteilt nach dem amtlichen Beurteilungsraster. Die Auswertung öffnet erst, wenn wir die amtlichen Unterlagen geprüft haben.',
              'zentralmatura-englisch': 'Lesen, Hören, Sprachverwendung im Kontext (geschlossene Formate) und Schreiben. Die Auswertung öffnet erst, wenn wir jede Lösung mit dem amtlichen Korrekturheft abgeglichen haben.',
              'zentralmatura-mathematik-ahs': 'Teil 1 (Grundkompetenzen) und Teil 2. Die Auswertung öffnet erst, wenn wir jede Lösung mit dem amtlichen Korrekturheft abgeglichen haben.',
              'medat': 'Aufnahmetest für Human- und Zahnmedizin. Die Testaufgaben werden nicht veröffentlicht – deshalb gibt es hier keine Auswertung.'},
    'e_open_rubric': 'Amtliches Korrekturheft',
    'e_self_note': 'Wählen Sie für jedes Kriterium die Stufe, die Ihr Text im Vergleich mit dem amtlichen Beurteilungsraster erreicht.',
    'file_gab': 'Amtliches Korrekturheft',
    'pick_part': 'Wählen Sie den Teil. ▶ Auswerten öffnet den Antwortbogen; sobald alles angekreuzt ist, kommt die Auswertung.',
    'about': 'Wir sammeln amtliche Prüfungen, deren Aufgaben und Lösungen die zuständigen Stellen frei veröffentlichen, und gleichen jede Lösung mit dem amtlichen Korrekturheft ab. '
             'Sie kreuzen Ihre Antworten im Browser an, ohne Anmeldung, und sehen sofort, wie viele richtig sind. Über die Note entscheidet allein die Prüfungskommission Ihrer Schule.',
    't_home_title': 'Zentralmatura (SRDP) und MedAT: Matura & Studium | {site}',
    'faq': [
        ['Woher stammt der Lösungsschlüssel?', 'Aus dem amtlichen Korrekturheft, das {org} veröffentlicht hat.'],
        ['Kann ich auch nur einen Teil auswerten?', 'Ja. Sie können jederzeit „Abgeben“ wählen; nicht angekreuzte Aufgaben zählen dann als leer.'],
        ['Gibt es verschiedene Termine?', 'Ja. Haupttermin, Herbsttermin und Wintertermin haben eigene Aufgaben und eigene Korrekturhefte – wählen Sie den Termin in der Liste.'],
        ['Sagt mir das Ergebnis meine Note?', 'Nein. Sie sehen die Zahl der richtigen Antworten. Die Note legt allein die Prüfungskommission fest.'],
    ],
    'side_upcoming': '📅 Nächste Termine',
    'side_upcoming_sm': '· amtliche Termine',
    'solve_slug': 'auswerten.html',
    'essay_slug': 'aufsatz.html',
    # Verordnung über Prüfungstermine für standardisierte Prüfungsgebiete 2026, 2027 und 2028 (BGBl. II Nr. 19/2025, RIS):
    # Wintertermin 2027: Deutsch Mo 11.01.2027, Englisch Di 12.01.2027, (angewandte) Mathematik Mi 13.01.2027;
    # Haupttermin 2027: Deutsch Mi 05.05.2027, (angewandte) Mathematik Mo 10.05.2027, Englisch Di 11.05.2027.  MedAT 2027: kein amtliches Datum gefunden → weggelassen.
    'upcoming': [
        {'name': 'Zentralmatura Deutsch', 'what': 'Wintertermin 2027', 'date': '2027-01-11', 'src': 'https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_II_19/BGBLA_2025_II_19.pdf'},
        {'name': 'Zentralmatura Englisch', 'what': 'Wintertermin 2027', 'date': '2027-01-12', 'src': 'https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_II_19/BGBLA_2025_II_19.pdf'},
        {'name': 'Zentralmatura Mathematik', 'what': 'Wintertermin 2027', 'date': '2027-01-13', 'src': 'https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_II_19/BGBLA_2025_II_19.pdf'},
        {'name': 'Zentralmatura Deutsch', 'what': 'Haupttermin 2027', 'date': '2027-05-05', 'src': 'https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_II_19/BGBLA_2025_II_19.pdf'},
        {'name': 'Zentralmatura Mathematik', 'what': 'Haupttermin 2027', 'date': '2027-05-10', 'src': 'https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_II_19/BGBLA_2025_II_19.pdf'},
        {'name': 'Zentralmatura Englisch', 'what': 'Haupttermin 2027', 'date': '2027-05-11', 'src': 'https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_II_19/BGBLA_2025_II_19.pdf'},
    ],
})
D['exam'] = E

# ------------------------------------------------------------------ Kontrolle: kein Koreanisch, keine Wörter aus Deutschland / der Schweiz / Portugiesisch
txt = json.dumps({k: v for k, v in D.items() if k not in ('_note', 'src_sub')}, ensure_ascii=False)
assert not re.search(r'[\uac00-\ud7a3]', txt), 'Korean in data'
bad = [w for w in ('Calculadora', 'Gabarito', 'caderno', 'provas', 'Mais ▾', 'Todas', 'Deutschland', 'Heilpraktiker', 'Abitur', 'Gesundheitsamt',
                   'Kultusminister', 'ELSTER', 'Rentenversicherung', 'Bundesagentur', 'Kindergeld', 'Elterngeld', 'Minijob', 'Erwartungshorizont',
                   'Tagesgeld', 'Dispo', 'Kaltmiete', 'Baufinanzierung', 'Bauzins', 'Sparerpauschbetrag', 'MwSt', 'Mehrwertsteuer', 'Krankenkasse', 'Abfindung',
                   'Januar', 'Brückentag', 'Rentenlücke', 'Gruppe A',
                   # Schweiz
                   'CHF', 'Franken', 'AHV', 'MWST', 'Kanton', 'Säule 3a', 'Strasse', 'massgeb', 'Massgeb', 'Grösse', 'gemäss', 'Schliessen', 'Lohnausweis', 'swissuniversities')
       if w in txt]
assert not bad, bad
assert not re.search(r'\bRente\b|\bRenten\b', txt), 'Rente (in Österreich: Pension)'
assert '«' not in txt and '»' not in txt, 'Schweizer Anführungszeichen'
# alle Adressen der Kacheln/Themen/Abläufe liegen in /at/
for grp in (D['seasons'], D['topics'], D['flows']):
    for g in grp:
        assert all(u.startswith('/at/') for u in g['items']), g
ART = '/home/claude/_site/assets/art'
if os.path.isdir(ART):
    for ic_ in [c['icon'] for c in D['categories']] + [t['icon'] for t in D['topics']]:
        assert os.path.exists(os.path.join(ART, ic_)), ic_
SITE = '/home/claude/_site'
if os.path.isdir(os.path.join(SITE, 'at')):
    fp_ = lambda u: os.path.join(SITE, u.lstrip('/') + ('index.html' if u.endswith('/') else ''))  # noqa
    for u in list(D['overrides']) + list(D['label_names']) + [x for g in D['seasons'] + D['topics'] + D['flows'] for x in g['items']]:
        assert os.path.exists(fp_(u)), u
    for u, subs in D['src_sub'].items():  # jede Ersetzung muss im Original vorkommen
        s = open(fp_(u), encoding='utf-8').read()
        for a, b in subs:
            assert a in s, (u, a)
            s = s.replace(a, b)
        # danach: keine deutschen/englischen Reste mehr auf diesen Seiten
        vis = re.sub(r'<script(?![^>]*ld\+json).*?</script>', '', s, flags=re.S)
        for w in ('Sparerpauschbetrag', 'Tagesgeld', 'Dispo', 'Kaltmiete', 'Bauzins', 'Baufinanzierung', 'Rentenlücke', 'gesetzliche Rente', 'Januar', 'Kanton', "Day</small>", 'Mehrwertsteuer'):
            assert w not in vis, (u, w)
    # alle 22 Seiten von /at/ sind zugeordnet
    allp = sorted('/at/' + f for f in os.listdir(os.path.join(SITE, 'at')) if f.endswith('.html') and f != 'index.html')
    miss = [u for u in allp if u not in D['overrides']]
    assert not miss, miss
out = os.path.join(HERE, 'at.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(txt))
