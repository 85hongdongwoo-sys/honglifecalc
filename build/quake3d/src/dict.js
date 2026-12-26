// USGS 지진 장소 이름 사전 — 영어 원문 | 중국어(간체) | 일본어 | 튀르키예어
// 나라·지역·바다·해령(바다 밑 산줄기)·섬 이름. 마을 이름은 옮기지 않는다.
const RAW = `
Afghanistan|阿富汗|アフガニスタン|Afganistan
Albania|阿尔巴尼亚|アルバニア|Arnavutluk
Algeria|阿尔及利亚|アルジェリア|Cezayir
American Samoa|美属萨摩亚|アメリカ領サモア|Amerikan Samoası
Andorra|安道尔|アンドラ|Andorra
Angola|安哥拉|アンゴラ|Angola
Anguilla|安圭拉|アンギラ|Anguilla
Antarctica|南极洲|南極|Antarktika
Antigua and Barbuda|安提瓜和巴布达|アンティグア・バーブーダ|Antigua ve Barbuda
Argentina|阿根廷|アルゼンチン|Arjantin
Armenia|亚美尼亚|アルメニア|Ermenistan
Aruba|阿鲁巴|アルバ|Aruba
Australia|澳大利亚|オーストラリア|Avustralya
Austria|奥地利|オーストリア|Avusturya
Azerbaijan|阿塞拜疆|アゼルバイジャン|Azerbaycan
Bahamas|巴哈马|バハマ|Bahamalar
Bahrain|巴林|バーレーン|Bahreyn
Bangladesh|孟加拉国|バングラデシュ|Bangladeş
Barbados|巴巴多斯|バルバドス|Barbados
Belarus|白俄罗斯|ベラルーシ|Belarus
Belgium|比利时|ベルギー|Belçika
Belize|伯利兹|ベリーズ|Belize
Bermuda|百慕大|バミューダ|Bermuda
Bhutan|不丹|ブータン|Butan
Bolivia|玻利维亚|ボリビア|Bolivya
Bosnia and Herzegovina|波斯尼亚和黑塞哥维那|ボスニア・ヘルツェゴビナ|Bosna-Hersek
Botswana|博茨瓦纳|ボツワナ|Botsvana
Brazil|巴西|ブラジル|Brezilya
British Virgin Islands|英属维尔京群岛|イギリス領ヴァージン諸島|Britanya Virjin Adaları
Brunei|文莱|ブルネイ|Brunei
Bulgaria|保加利亚|ブルガリア|Bulgaristan
Burma (Myanmar)|缅甸|ミャンマー|Myanmar
Burma|缅甸|ミャンマー|Myanmar
Myanmar|缅甸|ミャンマー|Myanmar
Burundi|布隆迪|ブルンジ|Burundi
Cambodia|柬埔寨|カンボジア|Kamboçya
Cameroon|喀麦隆|カメルーン|Kamerun
Canada|加拿大|カナダ|Kanada
Cape Verde|佛得角|カーボベルデ|Yeşil Burun Adaları
Cayman Islands|开曼群岛|ケイマン諸島|Cayman Adaları
Central African Republic|中非|中央アフリカ|Orta Afrika Cumhuriyeti
Chad|乍得|チャド|Çad
Chile|智利|チリ|Şili
China|中国|中国|Çin
Colombia|哥伦比亚|コロンビア|Kolombiya
Comoros|科摩罗|コモロ|Komorlar
Congo|刚果|コンゴ|Kongo
Republic of the Congo|刚果（布）|コンゴ共和国|Kongo Cumhuriyeti
Democratic Republic of the Congo|刚果（金）|コンゴ民主共和国|Kongo Demokratik Cumhuriyeti
Cook Islands|库克群岛|クック諸島|Cook Adaları
Costa Rica|哥斯达黎加|コスタリカ|Kosta Rika
Croatia|克罗地亚|クロアチア|Hırvatistan
Cuba|古巴|キューバ|Küba
Curacao|库拉索|キュラソー|Curaçao
Curaçao|库拉索|キュラソー|Curaçao
Cyprus|塞浦路斯|キプロス|Kıbrıs
Czechia|捷克|チェコ|Çekya
Czech Republic|捷克|チェコ|Çekya
Denmark|丹麦|デンマーク|Danimarka
Djibouti|吉布提|ジブチ|Cibuti
Dominica|多米尼克|ドミニカ国|Dominika
Dominican Republic|多米尼加|ドミニカ共和国|Dominik Cumhuriyeti
East Timor|东帝汶|東ティモール|Doğu Timor
Timor Leste|东帝汶|東ティモール|Doğu Timor
Timor-Leste|东帝汶|東ティモール|Doğu Timor
Ecuador|厄瓜多尔|エクアドル|Ekvador
Egypt|埃及|エジプト|Mısır
El Salvador|萨尔瓦多|エルサルバドル|El Salvador
Equatorial Guinea|赤道几内亚|赤道ギニア|Ekvator Ginesi
Eritrea|厄立特里亚|エリトリア|Eritre
Estonia|爱沙尼亚|エストニア|Estonya
Eswatini|埃斯瓦蒂尼|エスワティニ|Esvatini
Ethiopia|埃塞俄比亚|エチオピア|Etiyopya
Falkland Islands|福克兰群岛|フォークランド諸島|Falkland Adaları
Faroe Islands|法罗群岛|フェロー諸島|Faroe Adaları
Fiji|斐济|フィジー|Fiji
Finland|芬兰|フィンランド|Finlandiya
France|法国|フランス|Fransa
French Guiana|法属圭亚那|フランス領ギアナ|Fransız Guyanası
French Polynesia|法属波利尼西亚|フランス領ポリネシア|Fransız Polinezyası
French Southern Territories|法属南部领地|フランス領南方・南極地域|Fransız Güney Toprakları
Gabon|加蓬|ガボン|Gabon
Gambia|冈比亚|ガンビア|Gambiya
Germany|德国|ドイツ|Almanya
Ghana|加纳|ガーナ|Gana
Gibraltar|直布罗陀|ジブラルタル|Cebelitarık
Greece|希腊|ギリシャ|Yunanistan
Greenland|格陵兰|グリーンランド|Grönland
Grenada|格林纳达|グレナダ|Grenada
Guadeloupe|瓜德罗普|グアドループ|Guadeloupe
Guam|关岛|グアム|Guam
Guatemala|危地马拉|グアテマラ|Guatemala
Guinea|几内亚|ギニア|Gine
Guyana|圭亚那|ガイアナ|Guyana
Haiti|海地|ハイチ|Haiti
Heard Island and McDonald Islands|赫德岛和麦克唐纳群岛|ハード島とマクドナルド諸島|Heard Adası ve McDonald Adaları
Honduras|洪都拉斯|ホンジュラス|Honduras
Hong Kong|中国香港|香港|Hong Kong
Hungary|匈牙利|ハンガリー|Macaristan
Iceland|冰岛|アイスランド|İzlanda
India|印度|インド|Hindistan
Indonesia|印度尼西亚|インドネシア|Endonezya
Iran|伊朗|イラン|İran
Iraq|伊拉克|イラク|Irak
Ireland|爱尔兰|アイルランド|İrlanda
Israel|以色列|イスラエル|İsrail
Italy|意大利|イタリア|İtalya
Jamaica|牙买加|ジャマイカ|Jamaika
Japan|日本|日本|Japonya
Jordan|约旦|ヨルダン|Ürdün
Kazakhstan|哈萨克斯坦|カザフスタン|Kazakistan
Kenya|肯尼亚|ケニア|Kenya
Kiribati|基里巴斯|キリバス|Kiribati
Kosovo|科索沃|コソボ|Kosova
Kuwait|科威特|クウェート|Kuveyt
Kyrgyzstan|吉尔吉斯斯坦|キルギス|Kırgızistan
Laos|老挝|ラオス|Laos
Latvia|拉脱维亚|ラトビア|Letonya
Lebanon|黎巴嫩|レバノン|Lübnan
Lesotho|莱索托|レソト|Lesotho
Liberia|利比里亚|リベリア|Liberya
Libya|利比亚|リビア|Libya
Liechtenstein|列支敦士登|リヒテンシュタイン|Lihtenştayn
Lithuania|立陶宛|リトアニア|Litvanya
Luxembourg|卢森堡|ルクセンブルク|Lüksemburg
Madagascar|马达加斯加|マダガスカル|Madagaskar
Malawi|马拉维|マラウイ|Malavi
Malaysia|马来西亚|マレーシア|Malezya
Maldives|马尔代夫|モルディブ|Maldivler
Mali|马里|マリ|Mali
Malta|马耳他|マルタ|Malta
Marshall Islands|马绍尔群岛|マーシャル諸島|Marshall Adaları
Martinique|马提尼克|マルティニーク|Martinik
Mauritania|毛里塔尼亚|モーリタニア|Moritanya
Mauritius|毛里求斯|モーリシャス|Mauritius
Mayotte|马约特|マヨット|Mayotte
Mexico|墨西哥|メキシコ|Meksika
Micronesia|密克罗尼西亚|ミクロネシア|Mikronezya
Federated States of Micronesia|密克罗尼西亚联邦|ミクロネシア連邦|Mikronezya
Moldova|摩尔多瓦|モルドバ|Moldova
Monaco|摩纳哥|モナコ|Monako
Mongolia|蒙古国|モンゴル|Moğolistan
Montenegro|黑山|モンテネグロ|Karadağ
Montserrat|蒙特塞拉特|モントセラト|Montserrat
Morocco|摩洛哥|モロッコ|Fas
Mozambique|莫桑比克|モザンビーク|Mozambik
Namibia|纳米比亚|ナミビア|Namibya
Nauru|瑙鲁|ナウル|Nauru
Nepal|尼泊尔|ネパール|Nepal
Netherlands|荷兰|オランダ|Hollanda
New Caledonia|新喀里多尼亚|ニューカレドニア|Yeni Kaledonya
New Zealand|新西兰|ニュージーランド|Yeni Zelanda
Nicaragua|尼加拉瓜|ニカラグア|Nikaragua
Niger|尼日尔|ニジェール|Nijer
Nigeria|尼日利亚|ナイジェリア|Nijerya
Niue|纽埃|ニウエ|Niue
Norfolk Island|诺福克岛|ノーフォーク島|Norfolk Adası
North Korea|朝鲜|北朝鮮|Kuzey Kore
North Macedonia|北马其顿|北マケドニア|Kuzey Makedonya
Macedonia|北马其顿|北マケドニア|Kuzey Makedonya
Northern Mariana Islands|北马里亚纳群岛|北マリアナ諸島|Kuzey Mariana Adaları
Norway|挪威|ノルウェー|Norveç
Oman|阿曼|オマーン|Umman
Pakistan|巴基斯坦|パキスタン|Pakistan
Palau|帕劳|パラオ|Palau
Panama|巴拿马|パナマ|Panama
Papua New Guinea|巴布亚新几内亚|パプアニューギニア|Papua Yeni Gine
Paraguay|巴拉圭|パラグアイ|Paraguay
Peru|秘鲁|ペルー|Peru
Philippines|菲律宾|フィリピン|Filipinler
Pitcairn Islands|皮特凯恩群岛|ピトケアン諸島|Pitcairn Adaları
Poland|波兰|ポーランド|Polonya
Portugal|葡萄牙|ポルトガル|Portekiz
Puerto Rico|波多黎各|プエルトリコ|Porto Riko
Qatar|卡塔尔|カタール|Katar
Reunion|留尼汪|レユニオン|Réunion
Réunion|留尼汪|レユニオン|Réunion
Romania|罗马尼亚|ルーマニア|Romanya
Russia|俄罗斯|ロシア|Rusya
Rwanda|卢旺达|ルワンダ|Ruanda
Saint Helena|圣赫勒拿|セントヘレナ|Saint Helena
Saint Kitts and Nevis|圣基茨和尼维斯|セントクリストファー・ネイビス|Saint Kitts ve Nevis
Saint Lucia|圣卢西亚|セントルシア|Saint Lucia
Saint Vincent and the Grenadines|圣文森特和格林纳丁斯|セントビンセント・グレナディーン|Saint Vincent ve Grenadinler
Samoa|萨摩亚|サモア|Samoa
Sao Tome and Principe|圣多美和普林西比|サントメ・プリンシペ|São Tomé ve Príncipe
Saudi Arabia|沙特阿拉伯|サウジアラビア|Suudi Arabistan
Senegal|塞内加尔|セネガル|Senegal
Serbia|塞尔维亚|セルビア|Sırbistan
Seychelles|塞舌尔|セーシェル|Seyşeller
Sierra Leone|塞拉利昂|シエラレオネ|Sierra Leone
Singapore|新加坡|シンガポール|Singapur
Slovakia|斯洛伐克|スロバキア|Slovakya
Slovenia|斯洛文尼亚|スロベニア|Slovenya
Solomon Islands|所罗门群岛|ソロモン諸島|Solomon Adaları
Somalia|索马里|ソマリア|Somali
South Africa|南非|南アフリカ|Güney Afrika
South Georgia and the South Sandwich Islands|南乔治亚和南桑威奇群岛|サウスジョージア・サウスサンドウィッチ諸島|Güney Georgia ve Güney Sandwich Adaları
South Korea|韩国|韓国|Güney Kore
South Sudan|南苏丹|南スーダン|Güney Sudan
Spain|西班牙|スペイン|İspanya
Sri Lanka|斯里兰卡|スリランカ|Sri Lanka
Sudan|苏丹|スーダン|Sudan
Suriname|苏里南|スリナム|Surinam
Svalbard and Jan Mayen|斯瓦尔巴和扬马延|スヴァールバル諸島およびヤンマイエン島|Svalbard ve Jan Mayen
Sweden|瑞典|スウェーデン|İsveç
Switzerland|瑞士|スイス|İsviçre
Syria|叙利亚|シリア|Suriye
Taiwan|中国台湾|台湾|Tayvan
Tajikistan|塔吉克斯坦|タジキスタン|Tacikistan
Tanzania|坦桑尼亚|タンザニア|Tanzanya
Thailand|泰国|タイ|Tayland
Togo|多哥|トーゴ|Togo
Tokelau|托克劳|トケラウ|Tokelau
Tonga|汤加|トンガ|Tonga
Trinidad and Tobago|特立尼达和多巴哥|トリニダード・トバゴ|Trinidad ve Tobago
Tunisia|突尼斯|チュニジア|Tunus
Turkey|土耳其|トルコ|Türkiye
Türkiye|土耳其|トルコ|Türkiye
Turkmenistan|土库曼斯坦|トルクメニスタン|Türkmenistan
Tuvalu|图瓦卢|ツバル|Tuvalu
U.S. Virgin Islands|美属维尔京群岛|アメリカ領ヴァージン諸島|ABD Virjin Adaları
Uganda|乌干达|ウガンダ|Uganda
Ukraine|乌克兰|ウクライナ|Ukrayna
United Arab Emirates|阿联酋|アラブ首長国連邦|Birleşik Arap Emirlikleri
United Kingdom|英国|イギリス|Birleşik Krallık
UK|英国|イギリス|Birleşik Krallık
United States|美国|アメリカ|ABD
Uruguay|乌拉圭|ウルグアイ|Uruguay
Uzbekistan|乌兹别克斯坦|ウズベキスタン|Özbekistan
Vanuatu|瓦努阿图|バヌアツ|Vanuatu
Venezuela|委内瑞拉|ベネズエラ|Venezuela
Vietnam|越南|ベトナム|Vietnam
Wallis and Futuna|瓦利斯和富图纳|ウォリス・フツナ|Wallis ve Futuna
Western Sahara|西撒哈拉|西サハラ|Batı Sahra
Yemen|也门|イエメン|Yemen
Zambia|赞比亚|ザンビア|Zambiya
Zimbabwe|津巴布韦|ジンバブエ|Zimbabve
MX|墨西哥|メキシコ|Meksika
B.C.|下加利福尼亚州|バハ・カリフォルニア州|Aşağı Kaliforniya
Baja California|下加利福尼亚州|バハ・カリフォルニア州|Aşağı Kaliforniya
Mid-Atlantic Ridge|大西洋中脊|大西洋中央海嶺|Orta Atlantik Sırtı
Reykjanes Ridge|雷克雅内斯海岭|レイキャネス海嶺|Reykjanes Sırtı
Knipovich Ridge|克尼波维奇海岭|クニポビッチ海嶺|Knipovich Sırtı
Mohns Ridge|莫恩斯海岭|モーンズ海嶺|Mohns Sırtı
Gakkel Ridge|加克尔海岭|ガッケル海嶺|Gakkel Sırtı
Arctic Ocean|北冰洋|北極海|Arktik Okyanusu
Pacific-Antarctic Ridge|太平洋-南极海岭|太平洋南極海嶺|Pasifik-Antarktika Sırtı
East Pacific Rise|东太平洋海隆|東太平洋海膨|Doğu Pasifik Yükselimi
Chile Rise|智利海隆|チリ海膨|Şili Yükselimi
West Chile Rise|西智利海隆|西チリ海膨|Batı Şili Yükselimi
Galapagos Triple Junction|加拉帕戈斯三联点|ガラパゴス三重点|Galapagos Üçlü Kavşağı
Galápagos Triple Junction|加拉帕戈斯三联点|ガラパゴス三重点|Galapagos Üçlü Kavşağı
Galapagos Islands|加拉帕戈斯群岛|ガラパゴス諸島|Galapagos Adaları
Galápagos Islands|加拉帕戈斯群岛|ガラパゴス諸島|Galapagos Adaları
Southwest Indian Ridge|西南印度洋海岭|南西インド洋海嶺|Güneybatı Hint Sırtı
Southeast Indian Ridge|东南印度洋海岭|南東インド洋海嶺|Güneydoğu Hint Sırtı
Mid-Indian Ridge|中印度洋海岭|中央インド洋海嶺|Orta Hint Sırtı
Central Indian Ridge|中印度洋海岭|中央インド洋海嶺|Orta Hint Sırtı
Mid-Indian Rise|中印度洋海隆|中央インド洋海膨|Orta Hint Yükselimi
Carlsberg Ridge|卡尔斯伯格海岭|カールスバーグ海嶺|Carlsberg Sırtı
Owen Fracture Zone|欧文断裂带|オーエン断裂帯|Owen Kırık Zonu
Indian Ocean Triple Junction|印度洋三联点|インド洋三重点|Hint Okyanusu Üçlü Kavşağı
Western Indian-Antarctic Ridge|西印度洋-南极海岭|西インド洋南極海嶺|Batı Hint-Antarktika Sırtı
Indian Ocean|印度洋|インド洋|Hint Okyanusu
South Indian Ocean|南印度洋|南インド洋|Güney Hint Okyanusu
Pacific Ocean|太平洋|太平洋|Pasifik Okyanusu
South Pacific Ocean|南太平洋|南太平洋|Güney Pasifik Okyanusu
North Pacific Ocean|北太平洋|北太平洋|Kuzey Pasifik Okyanusu
Atlantic Ocean|大西洋|大西洋|Atlas Okyanusu
North Atlantic Ocean|北大西洋|北大西洋|Kuzey Atlas Okyanusu
South Atlantic Ocean|南大西洋|南大西洋|Güney Atlas Okyanusu
Scotia Sea|斯科舍海|スコシア海|Scotia Denizi
Drake Passage|德雷克海峡|ドレーク海峡|Drake Geçidi
South Sandwich Islands|南桑威奇群岛|サウスサンドウィッチ諸島|Güney Sandwich Adaları
South Georgia Island|南乔治亚岛|サウスジョージア島|Güney Georgia Adası
South Shetland Islands|南设得兰群岛|サウス・シェトランド諸島|Güney Shetland Adaları
Bouvet Island|布韦岛|ブーベ島|Bouvet Adası
Prince Edward Islands|爱德华王子群岛|プリンス・エドワード諸島|Prens Edward Adaları
Crozet Islands|克罗泽群岛|クロゼ諸島|Crozet Adaları
Kerguelen Islands|凯尔盖朗群岛|ケルゲレン諸島|Kerguelen Adaları
Heard Island|赫德岛|ハード島|Heard Adası
Macquarie Island|麦夸里岛|マッコーリー島|Macquarie Adası
Balleny Islands|巴勒尼群岛|バレニー諸島|Balleny Adaları
Auckland Islands|奥克兰群岛|オークランド諸島|Auckland Adaları
Chatham Islands|查塔姆群岛|チャタム諸島|Chatham Adaları
Kermadec Islands|克马德克群岛|ケルマデック諸島|Kermadec Adaları
Fiji Islands|斐济群岛|フィジー諸島|Fiji Adaları
Tonga Islands|汤加群岛|トンガ諸島|Tonga Adaları
Samoa Islands|萨摩亚群岛|サモア諸島|Samoa Adaları
Vanuatu Islands|瓦努阿图群岛|バヌアツ諸島|Vanuatu Adaları
Santa Cruz Islands|圣克鲁斯群岛|サンタクルーズ諸島|Santa Cruz Adaları
Loyalty Islands|洛亚蒂群岛|ロイヤリティ諸島|Loyalty Adaları
Mariana Islands|马里亚纳群岛|マリアナ諸島|Mariana Adaları
Easter Island|复活节岛|イースター島|Paskalya Adası
Juan Fernandez Islands|胡安·费尔南德斯群岛|フアン・フェルナンデス諸島|Juan Fernández Adaları
Revillagigedo Islands|雷维亚希赫多群岛|レビジャヒヘド諸島|Revillagigedo Adaları
Jan Mayen Island|扬马延岛|ヤンマイエン島|Jan Mayen Adası
Jan Mayen|扬马延岛|ヤンマイエン島|Jan Mayen Adası
Svalbard|斯瓦尔巴群岛|スヴァールバル諸島|Svalbard
Svalbard Islands|斯瓦尔巴群岛|スヴァールバル諸島|Svalbard Adaları
Greenland Sea|格陵兰海|グリーンランド海|Grönland Denizi
Norwegian Sea|挪威海|ノルウェー海|Norveç Denizi
Azores Islands|亚速尔群岛|アゾレス諸島|Azor Adaları
Azores|亚速尔群岛|アゾレス諸島|Azor Adaları
Azores-Cape St. Vincent Ridge|亚速尔-圣文森特角海岭|アゾレス・サン・ヴィセンテ岬海嶺|Azor-St. Vincent Burnu Sırtı
Canary Islands|加那利群岛|カナリア諸島|Kanarya Adaları
Madeira Islands|马德拉群岛|マデイラ諸島|Madeira Adaları
Ascension Island|阿森松岛|アセンション島|Ascension Adası
Tristan da Cunha|特里斯坦-达库尼亚|トリスタン・ダ・クーニャ|Tristan da Cunha
Caribbean Sea|加勒比海|カリブ海|Karayip Denizi
Leeward Islands|背风群岛|リーワード諸島|Rüzgâraltı Adaları
Windward Islands|向风群岛|ウィンドワード諸島|Rüzgârüstü Adaları
Virgin Islands|维尔京群岛|ヴァージン諸島|Virjin Adaları
Mona Passage|莫纳海峡|モナ海峡|Mona Geçidi
Gulf of Mexico|墨西哥湾|メキシコ湾|Meksika Körfezi
Gulf of California|加利福尼亚湾|カリフォルニア湾|Kaliforniya Körfezi
Gulf of Alaska|阿拉斯加湾|アラスカ湾|Alaska Körfezi
Central America|中美洲|中央アメリカ|Orta Amerika
Aleutian Islands|阿留申群岛|アリューシャン列島|Aleut Adaları
Andreanof Islands|安德烈亚诺夫群岛|アンドリアノフ諸島|Andreanof Adaları
Fox Islands|福克斯群岛|フォックス諸島|Fox Adaları
Rat Islands|拉特群岛|ラット諸島|Rat Adaları
Near Islands|尼尔群岛|ニア諸島|Near Adaları
Alaska Peninsula|阿拉斯加半岛|アラスカ半島|Alaska Yarımadası
Kodiak Island|科迪亚克岛|コディアック島|Kodiak Adası
Unimak Island|乌尼马克岛|ユニマック島|Unimak Adası
Kenai Peninsula|基奈半岛|キナイ半島|Kenai Yarımadası
Bering Sea|白令海|ベーリング海|Bering Denizi
Komandorskiye Ostrova|科曼多尔群岛|コマンドルスキー諸島|Komandor Adaları
Commander Islands|科曼多尔群岛|コマンドルスキー諸島|Komandor Adaları
Kamchatka|堪察加|カムチャツカ|Kamçatka
Kamchatka Peninsula|堪察加半岛|カムチャツカ半島|Kamçatka Yarımadası
Kuril Islands|千岛群岛|千島列島|Kuril Adaları
Kurile Islands|千岛群岛|千島列島|Kuril Adaları
Sea of Okhotsk|鄂霍次克海|オホーツク海|Ohotsk Denizi
Sea of Japan|日本海|日本海|Japon Denizi
East China Sea|东海|東シナ海|Doğu Çin Denizi
Yellow Sea|黄海|黄海|Sarı Deniz
South China Sea|南海|南シナ海|Güney Çin Denizi
Philippine Sea|菲律宾海|フィリピン海|Filipin Denizi
Philippine Islands|菲律宾群岛|フィリピン諸島|Filipin Adaları
Hokkaido|北海道|北海道|Hokkaido
Honshu|本州|本州|Honşu
Kyushu|九州|九州|Kyuşu
Shikoku|四国|四国|Şikoku
Izu Islands|伊豆群岛|伊豆諸島|Izu Adaları
Bonin Islands|小笠原群岛|小笠原諸島|Bonin Adaları
Volcano Islands|火山列岛|火山列島|Volkan Adaları
Ryukyu Islands|琉球群岛|南西諸島|Ryukyu Adaları
Mindanao|棉兰老岛|ミンダナオ島|Mindanao
Luzon|吕宋岛|ルソン島|Luzon
Samar|萨马岛|サマール島|Samar
Leyte|莱特岛|レイテ島|Leyte
Mindoro|民都洛岛|ミンドロ島|Mindoro
Panay|班乃岛|パナイ島|Panay
Negros|内格罗斯岛|ネグロス島|Negros
Babuyan Islands|巴布延群岛|バブヤン諸島|Babuyan Adaları
Celebes Sea|苏拉威西海|セレベス海|Celebes Denizi
Molucca Sea|马鲁古海|モルッカ海|Molucca Denizi
Banda Sea|班达海|バンダ海|Banda Denizi
Ceram Sea|斯兰海|セラム海|Seram Denizi
Seram|斯兰岛|セラム島|Seram
Flores Sea|弗洛勒斯海|フローレス海|Flores Denizi
Savu Sea|萨武海|サブ海|Savu Denizi
Java Sea|爪哇海|ジャワ海|Cava Denizi
Bismarck Sea|俾斯麦海|ビスマルク海|Bismarck Denizi
Solomon Sea|所罗门海|ソロモン海|Solomon Denizi
Coral Sea|珊瑚海|珊瑚海|Mercan Denizi
Tasman Sea|塔斯曼海|タスマン海|Tasman Denizi
Sumatra|苏门答腊|スマトラ島|Sumatra
Java|爪哇|ジャワ島|Cava
Bali|巴厘岛|バリ島|Bali
Lombok|龙目岛|ロンボク島|Lombok
Sumbawa|松巴哇岛|スンバワ島|Sumbava
Sumba|松巴岛|スンバ島|Sumba
Flores|弗洛勒斯岛|フローレス島|Flores
Timor|帝汶岛|ティモール島|Timor
Sulawesi|苏拉威西|スラウェシ島|Sulavesi
Minahasa|米纳哈萨|ミナハサ|Minahasa
Halmahera|哈马黑拉岛|ハルマヘラ島|Halmahera
Talaud Islands|塔劳群岛|タラウド諸島|Talaud Adaları
Papua|巴布亚|パプア|Papua
New Guinea|新几内亚|ニューギニア|Yeni Gine
New Britain|新不列颠岛|ニューブリテン島|Yeni Britanya
New Ireland|新爱尔兰岛|ニューアイルランド島|Yeni İrlanda
Bougainville|布干维尔岛|ブーゲンビル島|Bougainville
Admiralty Islands|阿德默勒尔蒂群岛|アドミラルティ諸島|Admiralty Adaları
Andaman Islands|安达曼群岛|アンダマン諸島|Andaman Adaları
Nicobar Islands|尼科巴群岛|ニコバル諸島|Nikobar Adaları
Andaman Sea|安达曼海|アンダマン海|Andaman Denizi
Bay of Bengal|孟加拉湾|ベンガル湾|Bengal Körfezi
Arabian Sea|阿拉伯海|アラビア海|Umman Denizi
Gulf of Aden|亚丁湾|アデン湾|Aden Körfezi
Gulf of Oman|阿曼湾|オマーン湾|Umman Körfezi
Persian Gulf|波斯湾|ペルシャ湾|Basra Körfezi
Red Sea|红海|紅海|Kızıldeniz
Caspian Sea|里海|カスピ海|Hazar Denizi
Black Sea|黑海|黒海|Karadeniz
Aegean Sea|爱琴海|エーゲ海|Ege Denizi
Ionian Sea|爱奥尼亚海|イオニア海|İyon Denizi
Adriatic Sea|亚得里亚海|アドリア海|Adriyatik Denizi
Mediterranean Sea|地中海|地中海|Akdeniz
Strait of Gibraltar|直布罗陀海峡|ジブラルタル海峡|Cebelitarık Boğazı
Crete|克里特岛|クレタ島|Girit
Dodecanese Islands|多德卡尼斯群岛|ドデカネス諸島|On İki Ada
Sicily|西西里岛|シチリア島|Sicilya
Chagos Archipelago|查戈斯群岛|チャゴス諸島|Chagos Takımadaları
Maldive Islands|马尔代夫群岛|モルディブ諸島|Maldiv Adaları
Hindu Kush|兴都库什|ヒンドゥークシュ|Hindukuş
Kashmir|克什米尔|カシミール|Keşmir
Xizang|西藏|チベット|Tibet
Tibet|西藏|チベット|Tibet
Xinjiang|新疆|新疆|Sincan
Sichuan|四川|四川省|Siçuan
Yunnan|云南|雲南省|Yunnan
Qinghai|青海|青海省|Çinghay
Gansu|甘肃|甘粛省|Gansu
Taiwan region|台湾地区|台湾付近|Tayvan bölgesi
Lake Baikal|贝加尔湖|バイカル湖|Baykal Gölü
Baja California Sur|南下加利福尼亚州|バハ・カリフォルニア・スル州|Güney Aşağı Kaliforniya
Oaxaca|瓦哈卡州|オアハカ州|Oaxaca
Guerrero|格雷罗州|ゲレロ州|Guerrero
Chiapas|恰帕斯州|チアパス州|Chiapas
Michoacan|米却肯州|ミチョアカン州|Michoacán
Michoacán|米却肯州|ミチョアカン州|Michoacán
Jalisco|哈利斯科州|ハリスコ州|Jalisco
Colima|科利马州|コリマ州|Colima
Veracruz|韦拉克鲁斯州|ベラクルス州|Veracruz
Sonora|索诺拉州|ソノラ州|Sonora
Tarapaca|塔拉帕卡大区|タラパカ州|Tarapacá
Antofagasta|安托法加斯塔大区|アントファガスタ州|Antofagasta
Atacama|阿塔卡马大区|アタカマ州|Atacama
Coquimbo|科金博大区|コキンボ州|Coquimbo
Valparaiso|瓦尔帕莱索大区|バルパライソ州|Valparaíso
Maule|马乌莱大区|マウレ州|Maule
Bio-Bio|比奥比奥大区|ビオビオ州|Biobío
Araucania|阿劳卡尼亚大区|アラウカニア州|Araucanía
Los Lagos|湖大区|ロス・ラゴス州|Los Lagos
Aisen|艾森大区|アイセン州|Aysén
Magallanes|麦哲伦大区|マガジャネス州|Magallanes
Jujuy|胡胡伊省|フフイ州|Jujuy
Salta|萨尔塔省|サルタ州|Salta
Santiago del Estero|圣地亚哥-德尔埃斯特罗省|サンティアゴ・デル・エステロ州|Santiago del Estero
Vancouver Island|温哥华岛|バンクーバー島|Vancouver Adası
Queen Charlotte Islands|夏洛特皇后群岛|クイーンシャーロット諸島|Queen Charlotte Adaları
Haida Gwaii|海达瓜伊|ハイダ・グワイ|Haida Gwaii
British Columbia|不列颠哥伦比亚省|ブリティッシュコロンビア州|Britanya Kolumbiyası
Yukon|育空|ユーコン準州|Yukon
Northwest Territories|西北地区|ノースウエスト準州|Kuzeybatı Toprakları
Nunavut|努纳武特|ヌナブト準州|Nunavut
Alberta|艾伯塔省|アルバータ州|Alberta
Quebec|魁北克省|ケベック州|Québec
Ontario|安大略省|オンタリオ州|Ontario
Baffin Island|巴芬岛|バフィン島|Baffin Adası
Labrador Sea|拉布拉多海|ラブラドル海|Labrador Denizi
Africa|非洲|アフリカ|Afrika
Europe|欧洲|ヨーロッパ|Avrupa
Asia|亚洲|アジア|Asya
South America|南美洲|南アメリカ|Güney Amerika
North America|北美洲|北アメリカ|Kuzey Amerika
Mauritius - Reunion|毛里求斯-留尼汪|モーリシャス・レユニオン|Mauritius-Réunion
Northern California|加利福尼亚州北部|カリフォルニア州北部|Kuzey Kaliforniya
Southern California|加利福尼亚州南部|カリフォルニア州南部|Güney Kaliforniya
Hudson Bay|哈得孙湾|ハドソン湾|Hudson Körfezi
`;

// 미국 주 — 중·일·튀르키예어는 앞에 나라 이름을 붙인다 (예: 美国阿拉斯加州)
const US = `
Alaska|AK|阿拉斯加州|アラスカ州|Alaska
Hawaii|HI|夏威夷州|ハワイ州|Hawaii
California|CA|加利福尼亚州|カリフォルニア州|Kaliforniya
Nevada|NV|内华达州|ネバダ州|Nevada
Oregon|OR|俄勒冈州|オレゴン州|Oregon
Washington|WA|华盛顿州|ワシントン州|Washington
Idaho|ID|爱达荷州|アイダホ州|Idaho
Montana|MT|蒙大拿州|モンタナ州|Montana
Wyoming|WY|怀俄明州|ワイオミング州|Wyoming
Utah|UT|犹他州|ユタ州|Utah
Colorado|CO|科罗拉多州|コロラド州|Colorado
Arizona|AZ|亚利桑那州|アリゾナ州|Arizona
New Mexico|NM|新墨西哥州|ニューメキシコ州|New Mexico
Texas|TX|得克萨斯州|テキサス州|Teksas
Oklahoma|OK|俄克拉何马州|オクラホマ州|Oklahoma
Kansas|KS|堪萨斯州|カンザス州|Kansas
Nebraska|NE|内布拉斯加州|ネブラスカ州|Nebraska
South Dakota|SD|南达科他州|サウスダコタ州|Güney Dakota
North Dakota|ND|北达科他州|ノースダコタ州|Kuzey Dakota
Minnesota|MN|明尼苏达州|ミネソタ州|Minnesota
Iowa|IA|艾奥瓦州|アイオワ州|Iowa
Missouri|MO|密苏里州|ミズーリ州|Missouri
Arkansas|AR|阿肯色州|アーカンソー州|Arkansas
Louisiana|LA|路易斯安那州|ルイジアナ州|Louisiana
Mississippi|MS|密西西比州|ミシシッピ州|Mississippi
Alabama|AL|亚拉巴马州|アラバマ州|Alabama
Tennessee|TN|田纳西州|テネシー州|Tennessee
Kentucky|KY|肯塔基州|ケンタッキー州|Kentucky
Illinois|IL|伊利诺伊州|イリノイ州|Illinois
Indiana|IN|印第安纳州|インディアナ州|Indiana
Ohio|OH|俄亥俄州|オハイオ州|Ohio
Michigan|MI|密歇根州|ミシガン州|Michigan
Wisconsin|WI|威斯康星州|ウィスコンシン州|Wisconsin
Florida|FL|佛罗里达州|フロリダ州|Florida
South Carolina|SC|南卡罗来纳州|サウスカロライナ州|Güney Carolina
North Carolina|NC|北卡罗来纳州|ノースカロライナ州|Kuzey Carolina
Virginia|VA|弗吉尼亚州|バージニア州|Virginia
West Virginia|WV|西弗吉尼亚州|ウェストバージニア州|Batı Virginia
Maryland|MD|马里兰州|メリーランド州|Maryland
Delaware|DE|特拉华州|デラウェア州|Delaware
Pennsylvania|PA|宾夕法尼亚州|ペンシルベニア州|Pensilvanya
New Jersey|NJ|新泽西州|ニュージャージー州|New Jersey
New York|NY|纽约州|ニューヨーク州|New York
Connecticut|CT|康涅狄格州|コネチカット州|Connecticut
Rhode Island|RI|罗得岛州|ロードアイランド州|Rhode Island
Massachusetts|MA|马萨诸塞州|マサチューセッツ州|Massachusetts
Vermont|VT|佛蒙特州|バーモント州|Vermont
New Hampshire|NH|新罕布什尔州|ニューハンプシャー州|New Hampshire
Maine|ME|缅因州|メーン州|Maine
`;

export const DICT = Object.create(null);
export const LOWER = Object.create(null); // 대소문자 무시 찾기
for (const line of RAW.split('\n')) {
  if (!line.trim()) continue;
  const [en, zh, ja, tr] = line.split('|');
  DICT[en] = { zh, ja, tr };
}
// 미국 주: 원래 이름과 두 글자 약자 모두
for (const line of US.split('\n')) {
  if (!line.trim()) continue;
  const [en, ab, zh, ja, tr] = line.split('|');
  const v = { zh: '美国' + zh, ja: 'アメリカ・' + ja, tr: tr + ', ABD' };
  DICT[en] = v;
  if (!DICT[ab]) DICT[ab] = v;
}
for (const k in DICT) LOWER[k.toLowerCase()] = DICT[k];
// 조지아: 미국 주(서경)와 나라(동경)를 경도로 가른다
export const GEORGIA = {
  country: { zh: '格鲁吉亚', ja: 'ジョージア', tr: 'Gürcistan' },
  us: { zh: '美国佐治亚州', ja: 'アメリカ・ジョージア州', tr: 'Georgia, ABD' },
};
