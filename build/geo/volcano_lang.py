# 화산 지도 — 언어별 공용 글자 (화면 글자·종류·나라 이름). 화산 이름은 GVP 원래 이름 그대로 둔다.
# 종류 키 = fetch_volcano.norm_type() 결과(영어 소문자, '(s)' 뺌). 값 = [이름, 묶음 번호]
# 묶음: 0 성층화산, 1 칼데라, 2 순상화산, 3 화산 지대·작은 화구, 4 해저 화산, 5 그 밖
GROUP_COL = ['#ef8a5c', '#8a7cf0', '#7fe0d6', '#f4a6c6', '#5aa9ff', '#c9cdf2']  # 화산 지대: 노랑은 사이트 공통 스크립트가 파랑으로 바꿔 범례가 틀려져 분홍으로 (2026-12-25)
TYPE_GROUP = {
    'stratovolcano': 0, 'caldera': 1, 'shield': 2, 'pyroclastic shield': 2,
    'volcanic field': 3, 'pyroclastic cone': 3, 'cone': 3, 'lava cone': 3, 'maar': 3, 'tuff cone': 3, 'tuff ring': 3,
    'fissure vent': 3, 'crater rows': 3, 'explosion crater': 3, 'lava field': 3,
    'submarine': 4,
    'lava dome': 5, 'complex': 5, 'compound': 5, 'subglacial': 5, 'unknown': 5,
}
TYPES = {
    'en': {'stratovolcano': 'Stratovolcano', 'caldera': 'Caldera', 'shield': 'Shield volcano', 'pyroclastic shield': 'Pyroclastic shield',
           'volcanic field': 'Volcanic field', 'pyroclastic cone': 'Pyroclastic cone', 'cone': 'Cone', 'lava cone': 'Lava cone', 'maar': 'Maar',
           'tuff cone': 'Tuff cone', 'tuff ring': 'Tuff ring', 'fissure vent': 'Fissure vents', 'crater rows': 'Crater rows',
           'explosion crater': 'Explosion crater', 'lava field': 'Lava field', 'submarine': 'Submarine volcano', 'lava dome': 'Lava dome',
           'complex': 'Complex volcano', 'compound': 'Compound volcano', 'subglacial': 'Subglacial volcano', 'unknown': 'Type not known'},
    'ja': {'stratovolcano': '成層火山', 'caldera': 'カルデラ', 'shield': '楯状火山', 'pyroclastic shield': '火砕楯状火山',
           'volcanic field': '火山群', 'pyroclastic cone': '火砕丘', 'cone': '火山丘', 'lava cone': '溶岩丘', 'maar': 'マール',
           'tuff cone': '凝灰岩丘', 'tuff ring': 'タフリング', 'fissure vent': '割れ目火口', 'crater rows': '火口列',
           'explosion crater': '爆裂火口', 'lava field': '溶岩原', 'submarine': '海底火山', 'lava dome': '溶岩ドーム',
           'complex': '複合火山', 'compound': '複式火山', 'subglacial': '氷河下火山', 'unknown': '種類不明'},
    'zh': {'stratovolcano': '层状火山', 'caldera': '破火山口', 'shield': '盾状火山', 'pyroclastic shield': '火山碎屑盾',
           'volcanic field': '火山群', 'pyroclastic cone': '火山碎屑锥', 'cone': '火山锥', 'lava cone': '熔岩锥', 'maar': '玛珥式火山口',
           'tuff cone': '凝灰岩锥', 'tuff ring': '凝灰岩环', 'fissure vent': '裂隙喷口', 'crater rows': '火山口链',
           'explosion crater': '爆裂火山口', 'lava field': '熔岩原', 'submarine': '海底火山', 'lava dome': '熔岩穹丘',
           'complex': '复式火山', 'compound': '复合火山', 'subglacial': '冰下火山', 'unknown': '类型不明'},
    'tr': {'stratovolcano': 'Stratovolkan', 'caldera': 'Kaldera', 'shield': 'Kalkan volkan', 'pyroclastic shield': 'Piroklastik kalkan',
           'volcanic field': 'Volkan alanı', 'pyroclastic cone': 'Piroklastik koni', 'cone': 'Volkan konisi', 'lava cone': 'Lav konisi', 'maar': 'Maar',
           'tuff cone': 'Tüf konisi', 'tuff ring': 'Tüf halkası', 'fissure vent': 'Yarık bacaları', 'crater rows': 'Krater dizisi',
           'explosion crater': 'Patlama krateri', 'lava field': 'Lav sahası', 'submarine': 'Denizaltı volkanı', 'lava dome': 'Lav domu',
           'complex': 'Karmaşık volkan', 'compound': 'Bileşik volkan', 'subglacial': 'Buzul altı volkanı', 'unknown': 'Türü bilinmiyor'},
}
GROUPS = {
    'en': ['Stratovolcanoes', 'Calderas', 'Shield volcanoes', 'Cones & fields', 'Submarine', 'Other'],
    'ja': ['成層火山', 'カルデラ', '楯状火山', '火山群・小火山', '海底火山', 'その他'],
    'zh': ['层状火山', '破火山口', '盾状火山', '火山群与小火山锥', '海底火山', '其他'],
    'tr': ['Stratovolkanlar', 'Kalderalar', 'Kalkan volkanlar', 'Koniler ve alanlar', 'Denizaltı', 'Diğer'],
}
ALL = {'en': 'All', 'ja': 'すべて', 'zh': '全部', 'tr': 'Tümü'}
# 화면 글자 (지도·3D 카드). {m} 미터, {f} 피트, {y} 해, {n} 개수
UI = {
    'en': dict(btn='3D view', pause='Pause', rotate='Rotate', flat='2D map', loading='Loading 3D globe…',
               noGL='3D view isn’t available in this browser (WebGL is turned off). The 2D map and the lists below keep working.',
               fail='The 3D globe couldn’t be loaded. The 2D map and the lists below keep working.',
               dataFail='The volcano list couldn’t be loaded right now. The tables below still show the main volcanoes.',
               lgNote='Cone height = elevation', close='Close', aria='3D globe of the world’s volcanoes', link='Smithsonian GVP page ↗',
               last='Last known eruption', lastFmt='Last known eruption: {y}', unknown='not known', ce='{y}', ceSmall='{y} CE', bce='{y} BCE', m='{m} m', ft='{f} ft', elUnknown='elevation not known',
               other='Other', shown='{n} volcanoes shown', mapAria='Map of volcanoes'),
    'ja': dict(btn='3D表示', pause='停止', rotate='回転', flat='平面地図', loading='3D地球を読み込み中…',
               noGL='このブラウザでは3D表示を使えません（WebGLが無効です）。平面地図と下の一覧はそのまま使えます。',
               fail='3D地球を読み込めませんでした。平面地図と下の一覧はそのまま使えます。',
               dataFail='火山の一覧を今は読み込めませんでした。下の表で主な火山を確認できます。',
               lgNote='円すいの高さ＝標高', close='閉じる', aria='世界の火山の3D地球儀', link='スミソニアンGVPの火山ページ ↗',
               last='最後の噴火', lastFmt='最後の噴火：{y}', unknown='不明', ce='{y}年', ceSmall='{y}年', bce='紀元前{y}年', m='{m} m', ft='{f} ft', elUnknown='標高不明',
               other='その他', shown='{n}か所を表示中', mapAria='火山の地図'),
    'zh': dict(btn='3D 地球', pause='暂停', rotate='旋转', flat='平面地图', loading='正在加载 3D 地球…',
               noGL='此浏览器无法显示 3D 地球（未开启 WebGL），平面地图和下方列表仍可正常使用。',
               fail='3D 地球加载失败，平面地图和下方列表仍可正常使用。',
               dataFail='暂时无法加载火山列表，下方表格仍列出主要火山。',
               lgNote='锥体高度 = 海拔', close='关闭', aria='全球火山 3D 地球', link='史密森尼 GVP 火山页面 ↗',
               last='最近一次喷发', lastFmt='最近一次喷发：{y}', unknown='不详', ce='{y}年', ceSmall='公元{y}年', bce='公元前{y}年', m='{m} 米', ft='{f} ft', elUnknown='海拔不详',
               other='其他', shown='显示 {n} 座火山', mapAria='火山地图'),
    'tr': dict(btn='3D görünüm', pause='Durdur', rotate='Döndür', flat='Düz harita', loading='3D küre yükleniyor…',
               noGL='Bu tarayıcıda 3D görünüm kullanılamıyor (WebGL kapalı). Düz harita ve aşağıdaki listeler çalışmaya devam ediyor.',
               fail='3D küre yüklenemedi. Düz harita ve aşağıdaki listeler çalışmaya devam ediyor.',
               dataFail='Volkan listesi şu anda yüklenemedi. Aşağıdaki tablolarda başlıca volkanlar yer alıyor.',
               lgNote='Koni yüksekliği = rakım', close='Kapat', aria='Dünya volkanlarının 3D küresi', link='Smithsonian GVP sayfası ↗',
               last='Bilinen son püskürme', lastFmt='Bilinen son püskürme: {y}', unknown='bilinmiyor', ce='{y}', ceSmall='MS {y}', bce='MÖ {y}', m='{m} m', ft='{f} ft', elUnknown='rakım bilinmiyor',
               other='Diğer', shown='{n} volkan gösteriliyor', mapAria='Volkan haritası'),
}
# GVP 나라 이름(영어) → 쪽 언어. '-' 로 이은 이름(국경 화산)은 나눠서 옮긴다. 없는 이름은 원문 그대로.
CN = {
 'ja': {'Germany': 'ドイツ', 'France': 'フランス', 'Spain': 'スペイン', 'Italy': 'イタリア', 'Greece': 'ギリシャ', 'Turkey': 'トルコ', 'Türkiye': 'トルコ',
        'Russia': 'ロシア', 'Georgia': 'ジョージア', 'Armenia': 'アルメニア', 'Azerbaijan': 'アゼルバイジャン', 'Yemen': 'イエメン', 'Eritrea': 'エリトリア',
        'Ethiopia': 'エチオピア', 'Djibouti': 'ジブチ', 'Kenya': 'ケニア', 'Tanzania': 'タンザニア', 'Uganda': 'ウガンダ', 'DR Congo': 'コンゴ民主共和国',
        'Rwanda': 'ルワンダ', 'Equatorial Guinea': '赤道ギニア', 'Cameroon': 'カメルーン', 'Niger': 'ニジェール', 'Mali': 'マリ', 'Algeria': 'アルジェリア',
        'Chad': 'チャド', 'Sudan': 'スーダン', 'Libya': 'リビア', 'Syria': 'シリア', 'Jordan': 'ヨルダン', 'Saudi Arabia': 'サウジアラビア', 'Iran': 'イラン',
        'Comoros': 'コモロ', 'Madagascar': 'マダガスカル', 'Australia': 'オーストラリア', 'South Africa': '南アフリカ', 'New Zealand': 'ニュージーランド',
        'Undersea Features': '海底（公海）', 'Tonga': 'トンガ', 'United States': 'アメリカ', 'Samoa': 'サモア', 'Fiji': 'フィジー',
        'Papua New Guinea': 'パプアニューギニア', 'Solomon Islands': 'ソロモン諸島', 'Vanuatu': 'バヌアツ', 'India': 'インド', 'Indonesia': 'インドネシア',
        'Philippines': 'フィリピン', 'China': '中国', 'Vietnam': 'ベトナム', 'Burma (Myanmar)': 'ミャンマー', 'Myanmar': 'ミャンマー', 'Taiwan': '台湾',
        'Japan': '日本', 'Japan - administered by Russia': '北方領土・ロシアが実効支配', 'Mongolia': 'モンゴル', 'North Korea': '北朝鮮', 'South Korea': '韓国',
        'Canada': 'カナダ', 'Mexico': 'メキシコ', 'Guatemala': 'グアテマラ', 'El Salvador': 'エルサルバドル', 'Honduras': 'ホンジュラス', 'Nicaragua': 'ニカラグア',
        'Costa Rica': 'コスタリカ', 'Panama': 'パナマ', 'Colombia': 'コロンビア', 'Ecuador': 'エクアドル', 'Peru': 'ペルー', 'Chile': 'チリ', 'Bolivia': 'ボリビア',
        'Argentina': 'アルゼンチン', 'Netherlands': 'オランダ', 'Saint Kitts and Nevis': 'セントクリストファー・ネービス', 'United Kingdom': 'イギリス',
        'Dominica': 'ドミニカ国', 'Saint Lucia': 'セントルシア', 'Saint Vincent and the Grenadines': 'セントビンセント・グレナディーン', 'Grenada': 'グレナダ',
        'Iceland': 'アイスランド', 'Norway': 'ノルウェー', 'Portugal': 'ポルトガル', 'Cape Verde': 'カーボベルデ', 'Cabo Verde': 'カーボベルデ', 'Antarctica': '南極',
        'Brazil': 'ブラジル', 'Denmark': 'デンマーク', 'Mauritius': 'モーリシャス', 'Pakistan': 'パキスタン', 'Afghanistan': 'アフガニスタン', 'Kyrgyzstan': 'キルギス',
        'Tajikistan': 'タジキスタン', 'Uzbekistan': 'ウズベキスタン', 'Kazakhstan': 'カザフスタン', 'Sao Tome and Principe': 'サントメ・プリンシペ',
        'Nigeria': 'ナイジェリア', 'Egypt': 'エジプト', 'Israel': 'イスラエル', 'Lebanon': 'レバノン', 'Malaysia': 'マレーシア', 'Thailand': 'タイ',
        'Cambodia': 'カンボジア', 'Laos': 'ラオス', 'East Timor': '東ティモール', 'Timor-Leste': '東ティモール', 'Micronesia': 'ミクロネシア', 'Palau': 'パラオ',
        'Kiribati': 'キリバス', 'Cook Islands': 'クック諸島', 'Hungary': 'ハンガリー', 'Slovakia': 'スロバキア', 'Czech Republic': 'チェコ', 'Czechia': 'チェコ',
        'Romania': 'ルーマニア', 'Martinique': 'マルティニーク', 'Guadeloupe': 'グアドループ', 'Montserrat': 'モントセラト'},
 'zh': {'Germany': '德国', 'France': '法国', 'Spain': '西班牙', 'Italy': '意大利', 'Greece': '希腊', 'Turkey': '土耳其', 'Türkiye': '土耳其',
        'Russia': '俄罗斯', 'Georgia': '格鲁吉亚', 'Armenia': '亚美尼亚', 'Azerbaijan': '阿塞拜疆', 'Yemen': '也门', 'Eritrea': '厄立特里亚',
        'Ethiopia': '埃塞俄比亚', 'Djibouti': '吉布提', 'Kenya': '肯尼亚', 'Tanzania': '坦桑尼亚', 'Uganda': '乌干达', 'DR Congo': '刚果（金）',
        'Rwanda': '卢旺达', 'Equatorial Guinea': '赤道几内亚', 'Cameroon': '喀麦隆', 'Niger': '尼日尔', 'Mali': '马里', 'Algeria': '阿尔及利亚',
        'Chad': '乍得', 'Sudan': '苏丹', 'Libya': '利比亚', 'Syria': '叙利亚', 'Jordan': '约旦', 'Saudi Arabia': '沙特阿拉伯', 'Iran': '伊朗',
        'Comoros': '科摩罗', 'Madagascar': '马达加斯加', 'Australia': '澳大利亚', 'South Africa': '南非', 'New Zealand': '新西兰',
        'Undersea Features': '海底（公海）', 'Tonga': '汤加', 'United States': '美国', 'Samoa': '萨摩亚', 'Fiji': '斐济',
        'Papua New Guinea': '巴布亚新几内亚', 'Solomon Islands': '所罗门群岛', 'Vanuatu': '瓦努阿图', 'India': '印度', 'Indonesia': '印度尼西亚',
        'Philippines': '菲律宾', 'China': '中国', 'Vietnam': '越南', 'Burma (Myanmar)': '缅甸', 'Myanmar': '缅甸', 'Taiwan': '中国台湾',
        'Japan': '日本', 'Japan - administered by Russia': '日本（俄罗斯实际管辖）', 'Mongolia': '蒙古', 'North Korea': '朝鲜', 'South Korea': '韩国',
        'Canada': '加拿大', 'Mexico': '墨西哥', 'Guatemala': '危地马拉', 'El Salvador': '萨尔瓦多', 'Honduras': '洪都拉斯', 'Nicaragua': '尼加拉瓜',
        'Costa Rica': '哥斯达黎加', 'Panama': '巴拿马', 'Colombia': '哥伦比亚', 'Ecuador': '厄瓜多尔', 'Peru': '秘鲁', 'Chile': '智利', 'Bolivia': '玻利维亚',
        'Argentina': '阿根廷', 'Netherlands': '荷兰', 'Saint Kitts and Nevis': '圣基茨和尼维斯', 'United Kingdom': '英国',
        'Dominica': '多米尼克', 'Saint Lucia': '圣卢西亚', 'Saint Vincent and the Grenadines': '圣文森特和格林纳丁斯', 'Grenada': '格林纳达',
        'Iceland': '冰岛', 'Norway': '挪威', 'Portugal': '葡萄牙', 'Cape Verde': '佛得角', 'Cabo Verde': '佛得角', 'Antarctica': '南极洲',
        'Brazil': '巴西', 'Denmark': '丹麦', 'Mauritius': '毛里求斯', 'Pakistan': '巴基斯坦', 'Afghanistan': '阿富汗', 'Kyrgyzstan': '吉尔吉斯斯坦',
        'Tajikistan': '塔吉克斯坦', 'Uzbekistan': '乌兹别克斯坦', 'Kazakhstan': '哈萨克斯坦', 'Sao Tome and Principe': '圣多美和普林西比',
        'Nigeria': '尼日利亚', 'Egypt': '埃及', 'Israel': '以色列', 'Lebanon': '黎巴嫩', 'Malaysia': '马来西亚', 'Thailand': '泰国',
        'Cambodia': '柬埔寨', 'Laos': '老挝', 'East Timor': '东帝汶', 'Timor-Leste': '东帝汶', 'Micronesia': '密克罗尼西亚', 'Palau': '帕劳',
        'Kiribati': '基里巴斯', 'Cook Islands': '库克群岛', 'Hungary': '匈牙利', 'Slovakia': '斯洛伐克', 'Czech Republic': '捷克', 'Czechia': '捷克',
        'Romania': '罗马尼亚', 'Martinique': '马提尼克', 'Guadeloupe': '瓜德罗普', 'Montserrat': '蒙特塞拉特'},
 'tr': {'Germany': 'Almanya', 'France': 'Fransa', 'Spain': 'İspanya', 'Italy': 'İtalya', 'Greece': 'Yunanistan', 'Turkey': 'Türkiye', 'Türkiye': 'Türkiye',
        'Russia': 'Rusya', 'Georgia': 'Gürcistan', 'Armenia': 'Ermenistan', 'Azerbaijan': 'Azerbaycan', 'Yemen': 'Yemen', 'Eritrea': 'Eritre',
        'Ethiopia': 'Etiyopya', 'Djibouti': 'Cibuti', 'Kenya': 'Kenya', 'Tanzania': 'Tanzanya', 'Uganda': 'Uganda', 'DR Congo': 'Kongo Demokratik Cumhuriyeti',
        'Rwanda': 'Ruanda', 'Equatorial Guinea': 'Ekvator Ginesi', 'Cameroon': 'Kamerun', 'Niger': 'Nijer', 'Mali': 'Mali', 'Algeria': 'Cezayir',
        'Chad': 'Çad', 'Sudan': 'Sudan', 'Libya': 'Libya', 'Syria': 'Suriye', 'Jordan': 'Ürdün', 'Saudi Arabia': 'Suudi Arabistan', 'Iran': 'İran',
        'Comoros': 'Komorlar', 'Madagascar': 'Madagaskar', 'Australia': 'Avustralya', 'South Africa': 'Güney Afrika', 'New Zealand': 'Yeni Zelanda',
        'Undersea Features': 'Okyanus tabanı (uluslararası sular)', 'Tonga': 'Tonga', 'United States': 'ABD', 'Samoa': 'Samoa', 'Fiji': 'Fiji',
        'Papua New Guinea': 'Papua Yeni Gine', 'Solomon Islands': 'Solomon Adaları', 'Vanuatu': 'Vanuatu', 'India': 'Hindistan', 'Indonesia': 'Endonezya',
        'Philippines': 'Filipinler', 'China': 'Çin', 'Vietnam': 'Vietnam', 'Burma (Myanmar)': 'Myanmar', 'Myanmar': 'Myanmar', 'Taiwan': 'Tayvan',
        'Japan': 'Japonya', 'Japan - administered by Russia': 'Japonya (Rusya yönetiminde)', 'Mongolia': 'Moğolistan', 'North Korea': 'Kuzey Kore', 'South Korea': 'Güney Kore',
        'Canada': 'Kanada', 'Mexico': 'Meksika', 'Guatemala': 'Guatemala', 'El Salvador': 'El Salvador', 'Honduras': 'Honduras', 'Nicaragua': 'Nikaragua',
        'Costa Rica': 'Kosta Rika', 'Panama': 'Panama', 'Colombia': 'Kolombiya', 'Ecuador': 'Ekvador', 'Peru': 'Peru', 'Chile': 'Şili', 'Bolivia': 'Bolivya',
        'Argentina': 'Arjantin', 'Netherlands': 'Hollanda', 'Saint Kitts and Nevis': 'Saint Kitts ve Nevis', 'United Kingdom': 'Birleşik Krallık',
        'Dominica': 'Dominika', 'Saint Lucia': 'Saint Lucia', 'Saint Vincent and the Grenadines': 'Saint Vincent ve Grenadinler', 'Grenada': 'Grenada',
        'Iceland': 'İzlanda', 'Norway': 'Norveç', 'Portugal': 'Portekiz', 'Cape Verde': 'Yeşil Burun Adaları', 'Cabo Verde': 'Yeşil Burun Adaları', 'Antarctica': 'Antarktika',
        'Brazil': 'Brezilya', 'Denmark': 'Danimarka', 'Mauritius': 'Mauritius', 'Pakistan': 'Pakistan', 'Afghanistan': 'Afganistan', 'Kyrgyzstan': 'Kırgızistan',
        'Tajikistan': 'Tacikistan', 'Uzbekistan': 'Özbekistan', 'Kazakhstan': 'Kazakistan', 'Sao Tome and Principe': 'São Tomé ve Príncipe',
        'Nigeria': 'Nijerya', 'Egypt': 'Mısır', 'Israel': 'İsrail', 'Lebanon': 'Lübnan', 'Malaysia': 'Malezya', 'Thailand': 'Tayland',
        'Cambodia': 'Kamboçya', 'Laos': 'Laos', 'East Timor': 'Doğu Timor', 'Timor-Leste': 'Doğu Timor', 'Micronesia': 'Mikronezya', 'Palau': 'Palau',
        'Kiribati': 'Kiribati', 'Cook Islands': 'Cook Adaları', 'Hungary': 'Macaristan', 'Slovakia': 'Slovakya', 'Czech Republic': 'Çekya', 'Czechia': 'Çekya',
        'Romania': 'Romanya', 'Martinique': 'Martinik', 'Guadeloupe': 'Guadeloupe', 'Montserrat': 'Montserrat'},
}
SEP = {'en': ' / ', 'ja': '・', 'zh': '、', 'tr': ' / '}


def country(name, lang):
    """GVP 나라 이름 → 쪽 언어 (국경 화산 'Chile-Argentina' → 'チリ・アルゼンチン')"""
    if lang == 'en':
        return name.replace('-', ' / ') if '-' in name and ' - ' not in name else name
    d = CN[lang]
    if name in d:
        return d[name]
    if '-' in name and ' - ' not in name:
        parts = name.split('-')
        if all(p in d for p in parts):
            return SEP[lang].join(d[p] for p in parts)
    return None  # 모르는 이름 → 생성기가 알려 주고 원문을 씀


def type_of(key, lang):
    k = key if key in TYPE_GROUP else None
    if k is None:
        return [UI[lang]['other'], 5]
    return [TYPES[lang][k], TYPE_GROUP[k]]
