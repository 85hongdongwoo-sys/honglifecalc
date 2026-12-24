# 화산 지도 — 쪽마다 따로 쓴 글 (영어 6쪽은 나라마다 내용이 다르게, 일본어·중국어·튀르키예어는 그 나라 이야기로).
# 숫자는 모두 자료(S)에서 계산해 넣는다 — 지어낸 숫자 없음. 일반 지식 문장은 공식 기관(USGS, NRCan, PHIVOLCS, GeoNet, 気象庁 등)이 밝힌 사실만.
from html import escape as _e

E = lambda s: _e(str(s), quote=True)


def pl(n, one, many):
    return one if n == 1 else many


def ordinal(n):
    return {1: 'first', 2: 'second', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth'}.get(n, f'{n}th')


def top_types(S, k=3, sep=', '):
    if S['lang'] in ('ja', 'zh'):
        return sep.join(f'{t}（{S["N"](c)}）' for t, c in S['types'][:k])
    return sep.join(f'{t} ({S["N"](c)})' for t, c in S['types'][:k])


def first(lst, i=0):
    return lst[i] if len(lst) > i else None


def nm_el(S, r):
    return f'{r["n"]} ({S["E"](r["el"])})' if r else '—'


def find(S, *names):
    """자료에서 이름으로 화산 찾기 (없으면 None — 문장에서 숫자를 빼고 씀)"""
    low = {r['n'].lower(): r for r in S['mine']}
    for n in names:
        if n.lower() in low:
            return low[n.lower()]
    return None


def ly_of(S, *names):
    r = find(S, *names)
    return S['Y'](r['ly']) if r and r['ly'] is not None else None


TH_EN = ['Volcano', 'Type', 'Elevation', 'Last known eruption']
SRC_EN = ('Data: Smithsonian Institution Global Volcanism Program, “Volcanoes of the World”, Holocene list — {n} volcanoes worldwide '
          '(version {ver}, {date}; copied to this page on {fetched}). The list is refreshed once a week. It is a scientific catalogue, not a warning service.')
CC0_EN = 'GVP content is released under CC0 (no rights reserved).'


def links_en(cc, quake_txt, aurora_txt=None):
    def f():
        s = f'<a href="/{cc}/earthquake-map.html">{E(quake_txt)}</a>'
        if aurora_txt:
            s += f' · <a href="/{cc}/aurora-forecast.html">{E(aurora_txt)}</a>'
        return s
    return f


def us_regions(S):
    ak = hi = mar = 0
    for r in S['mine']:
        la, lo = r['lat'], r['lon']
        if la > 51 and (lo < -129 or lo > 170):
            ak += 1
        elif 18 < la < 23 and -161 < lo < -154:
            hi += 1
        elif 12 < la < 23 and 140 < lo < 150:
            mar += 1
    return ak, hi, mar, S['n'] - ak - hi - mar


# ======================================================================== United States
def _us_art(S):
    ak, hi, mar, west = us_regions(S)
    t0 = first(S['tall'])
    rain, sth, kil, ys = (ly_of(S, 'Rainier'), ly_of(S, 'St. Helens'), ly_of(S, 'Kilauea'), find(S, 'Yellowstone'))
    mlr = find(S, 'Mauna Loa')
    ml = S['Y'](mlr['ly']) if mlr and (mlr['ly'] or 0) >= 2022 else None
    return f'''<h2 id="where">Where the volcanoes of the United States are</h2>
<p>The Smithsonian list counts {S["N"](S["n"])} volcanoes in the United States and its Pacific territories that have been active in the last 11,700 years.
They are not spread evenly. Roughly {S["N"](ak)} sit in Alaska, mostly along the Aleutian arc and the Alaska Peninsula, where the Pacific plate dives under North America.
About {S["N"](hi)} are in Hawaii, {S["N"](mar)} around the Mariana Islands (many of them under the sea), and {S["N"](west)} in the lower 48 states — the Cascade Range from Washington to northern California,
plus volcanic fields scattered across Oregon, Idaho, Nevada, Utah, Arizona and New Mexico.</p>
<p>Press <b>3D view</b> to spin the globe: the long chain of cones curving from Alaska towards Kamchatka is the clearest picture of the Ring of Fire you will see on any map.</p>
<h2 id="tallest">Alaska giants, Cascade peaks and Hawaiian shields</h2>
<p>{E(t0["n"]) if t0 else ""} tops the list at {E(S["E"](t0["el"])) if t0 else ""}. The ranking above uses the summit elevation recorded by the Smithsonian, measured from sea level,
so the Hawaiian giants look smaller than they are: Mauna Kea and Mauna Loa start several kilometres below the waves, and measured from the sea floor they are among the largest mountains on Earth.
In the Cascades, Mount Rainier is the highest peak{" (last known eruption " + E(rain) + ")" if rain else ""}; its glaciers are the reason scientists watch it closely, because melting ice and loose rock can form fast mudflows called lahars.</p>
<h2 id="watch">Which US volcanoes are watched most closely</h2>
<p>The U.S. Geological Survey runs five volcano observatories: Alaska, Cascades, Hawaiian, Yellowstone and California. They use four alert levels for people on the ground —
<b>Normal, Advisory, Watch and Warning</b> — and a colour code for pilots (green, yellow, orange, red). The Smithsonian list on this page tells you <i>where</i> volcanoes are and when they last erupted;
for today’s alert level always check the USGS Volcano Hazards Program.</p>
<p>Recent eruptions that made the news: Mount St. Helens in 1980{" (its latest entry in the list: " + E(sth) + ")" if sth else ""}, Kīlauea’s lower East Rift Zone in 2018{" (latest entry: " + E(kil) + ")" if kil else ""},
and Mauna Loa in late 2022, its first eruption since 1984{" (latest entry: " + E(ml) + ")" if ml else ""}.</p>
<h2 id="types">Volcano types you will see on the US map</h2>
<p>The most common types in the US part of the list are {E(top_types(S))}. Stratovolcanoes are the steep, layered cones of the Cascades and Alaska; shield volcanoes are the broad, gentle domes of Hawaii built from runny lava;
volcanic fields are groups of many small cones and vents, typical of the desert Southwest. {"Yellowstone is listed as a " + E(ys["ty"].lower()) + ": a huge collapsed crater rather than a single mountain." if ys else ""}
Use the filter buttons above the map to show one group at a time.</p>
<h2 id="read">How to read the map and the table</h2>
<p>Each dot is one volcano from the Smithsonian “Volcanoes of the World” Holocene list. Dot size grows with elevation, colour shows the type group. Tap a dot for the name, type, elevation (in metres and feet) and the year of the last known eruption.
“Last known eruption” is the most recent eruption with good evidence, not a forecast. A blank or “not known” year means the volcano is young enough to be on the list, but its last eruption has not been dated.</p>'''


def _us_faq(S):
    t0, t1 = first(S['tall']), first(S['tall'], 1)
    ak = us_regions(S)[0]
    return [
        ('How many active volcanoes are in the United States?', f'The Smithsonian Global Volcanism Program lists {S["N"](S["n"])} US volcanoes that were active in the last 11,700 years. {S["N"](S["n1900"])} of them have a recorded eruption in 1900 or later, and {S["N"](S["n2000"])} since 2000.'),
        ('What is the tallest volcano in the US?', f'By summit elevation it is {t0["n"]} at {S["E"](t0["el"])}, followed by {t1["n"]} ({S["E"](t1["el"])}).' if t0 and t1 else 'See the table of tallest volcanoes above.'),
        ('Which state has the most volcanoes?', f'Alaska, by far — about {S["N"](ak)} of the US volcanoes in the list are there, most of them on the Aleutian Islands and the Alaska Peninsula.'),
        ('Is Yellowstone an active volcano?', 'Yes. Yellowstone is a caldera system that is still active; the USGS Yellowstone Volcano Observatory monitors earthquakes, ground movement and hot springs there every day. Its most recent lava flows are about 70,000 years old.'),
        ('Where can I check current volcano alerts in the US?', 'On the USGS Volcano Hazards Program website, which shows the current alert level and aviation colour code for each monitored volcano. This map is a reference catalogue and is updated weekly, not minute by minute.'),
        ('Why are the Hawaiian volcanoes not the tallest on the list?', 'The list measures height above sea level. Mauna Kea and Mauna Loa rise from the deep ocean floor, so most of their bulk is under water.'),
        ('Can I see volcanoes near me?', 'Zoom the map to your area or switch to the 3D globe. The dots are placed at the summit coordinates from the Smithsonian list; tap one to open its full GVP profile.'),
    ]


# ======================================================================== Canada
def _ca_art(S):
    t0 = first(S['tall'])
    me, ts, ga = find(S, 'Meager'), find(S, 'Tseax River Cone', 'Tseax Cone', 'Tseax'), find(S, 'Garibaldi')
    return f'''<h2 id="where">Canada’s volcanoes: almost all in the west</h2>
<p>Most Canadians never think of their country as volcanic, yet the Smithsonian list includes {S["N"](S["n"])} Canadian volcanoes that have erupted within the last 11,700 years.
Nearly all are in British Columbia and Yukon. The southern group, the <b>Garibaldi Volcanic Belt</b>, runs north from the Fraser Valley past Squamish and Whistler{" and includes " + E(ga["n"]) if ga else ""};
it is the Canadian end of the Cascade arc that continues into Washington and Oregon. Further north, the <b>Northern Cordilleran Volcanic Province</b> spreads cones and lava fields across northwestern BC and Yukon,
and inland lies the Wells Gray–Clearwater field with its lava canyons and waterfalls.</p>
<h2 id="tallest">Highest volcanoes in Canada</h2>
<p>{E(t0["n"]) + " is the highest at " + E(S["E"](t0["el"])) + "." if t0 else ""} Canadian volcanoes are mostly quiet, glacier-covered mountains, so they rarely look like the smoking cones in travel photos.
Height alone says little about danger here: steep, ice-capped peaks can shed huge landslides even without an eruption. In August 2010 part of the Mount Meager massif collapsed in one of the largest landslides in Canadian history.</p>
<h2 id="recent">The most recent eruptions in Canada</h2>
<p>The last large explosive eruption in Canada came from the Mount Meager massif about 2,360 years ago{" (listed as " + E(S["Y"](me["ly"])) + ")" if me and me["ly"] is not None else ""}; its ash has been found as far away as Alberta.
The deadliest was the <b>Tseax</b> cone in the Nass Valley around 1700{" (listed as " + E(S["Y"](ts["ly"])) + ")" if ts and ts["ly"] is not None else ""}: lava flows dammed rivers and, according to Nisga’a oral history, about 2,000 people died from the eruption.
The table above sorts Canadian volcanoes by their last dated eruption so you can see which ones were active most recently.</p>
<h2 id="watch">Who monitors volcanoes in Canada</h2>
<p>Natural Resources Canada, through the Geological Survey of Canada, studies and tracks Canadian volcanoes and is the official source for volcanic hazard information. Ash from eruptions in Alaska can also drift over Canada, which is why
air travel advisories sometimes mention volcanoes even when nothing is happening in BC. This page does not issue alerts; it shows the reference list from the Smithsonian Institution.</p>
<h2 id="types">What kinds of volcanoes Canada has</h2>
<p>In the Canadian part of the list the most common types are {E(top_types(S))}. Small cinder cones and lava fields dominate the north, while the southwest has tall stratovolcanoes built from layers of ash and lava.
Some Canadian volcanoes erupted under thick ice sheets and are listed as subglacial — flat-topped “tuyas” are a typical landform of northern BC.</p>'''


def _ca_faq(S):
    t0 = first(S['tall'])
    return [
        ('Does Canada have active volcanoes?', f'Yes. The Smithsonian list includes {S["N"](S["n"])} Canadian volcanoes active in the last 11,700 years. None is erupting today, but several, such as the Mount Meager massif and Mount Garibaldi, are considered potentially active.'),
        ('Where is the nearest volcano to Vancouver?', 'Mount Garibaldi, north of Squamish, is the best-known volcano near Vancouver. The Mount Meager massif lies further north, past Pemberton. Mount Baker in Washington State is also visible from the Lower Mainland.'),
        ('What is the highest volcano in Canada?', f'{t0["n"]} at {S["E"](t0["el"])}, according to the Smithsonian list.' if t0 else 'See the table of the highest volcanoes above.'),
        ('When did a volcano last erupt in Canada?', 'The most recent well-dated eruptions are small lava flows in northern British Columbia within the last few hundred years; the Tseax cone erupted around 1700. Check the “most recent eruptions” table for the exact years in the Smithsonian list.'),
        ('Could an eruption in Alaska affect Canada?', 'Yes, mainly through volcanic ash in the air. Ash clouds can disrupt flights across western and northern Canada even when the eruption is far away.'),
        ('Why does the map show volcanoes outside Canada?', 'The map and the 3D globe show the whole Smithsonian list worldwide; the page starts on western Canada. Use the filters to look at one volcano type at a time.'),
    ]


# ======================================================================== Philippines
def _ph_art(S):
    t0 = first(S['tall'])
    ma, ta, pi, ka = ly_of(S, 'Mayon'), ly_of(S, 'Taal'), ly_of(S, 'Pinatubo'), ly_of(S, 'Kanlaon')
    return f'''<h2 id="where">Why the Philippines has so many volcanoes</h2>
<p>The Philippine islands sit between two subduction zones on the western edge of the Pacific Ring of Fire. The Smithsonian list includes {S["N"](S["n"])} volcanoes in the Philippines,
{S["N"](S["n1900"])} of them with an eruption recorded since 1900. They form chains that follow the trenches: Luzon from the Babuyan and Batanes islands down to Bicol, the Visayas around Negros and Camiguin,
and Mindanao. On the 3D globe you can follow the line from Taiwan through the archipelago to Indonesia.</p>
<h2 id="tallest">Highest volcanoes in the Philippines</h2>
<p>{(E(t0["n"]) + " is the highest at " + E(S["E"](t0["el"])) + ".") if t0 else ""} Height is only one part of the story: Taal, one of the most dangerous volcanoes in the country, rises just a few hundred metres above its lake,
because most of the volcano is a large caldera hidden under Taal Lake.</p>
<h2 id="famous">Mayon, Taal, Pinatubo and Kanlaon</h2>
<p><b>Mayon</b> in Albay is famous for its almost perfect cone and is the most frequently active volcano in the Philippines{" — last eruption in the list: " + E(ma) if ma else ""}. PHIVOLCS keeps a 6-kilometre permanent danger zone around it.
<b>Taal</b> in Batangas erupted in January 2020 and sent ash over Metro Manila{" (latest entry: " + E(ta) + ")" if ta else ""}.
<b>Pinatubo</b> in Zambales produced the second-largest eruption of the 20th century on 15 June 1991{" (latest entry: " + E(pi) + ")" if pi else ""}, cooling the whole planet slightly for about two years.
<b>Kanlaon</b> on Negros Island erupted again in 2024{" (latest entry: " + E(ka) + ")" if ka else ""}, forcing evacuations in Negros Occidental and Negros Oriental.</p>
<h2 id="alert">PHIVOLCS alert levels</h2>
<p>The Philippine Institute of Volcanology and Seismology (PHIVOLCS) is the official source for eruption warnings. It uses volcano alert levels from 0 (normal) to 5 (hazardous eruption in progress) and publishes daily bulletins for restive volcanoes.
This map does not replace those bulletins: it shows the Smithsonian reference list, refreshed weekly, so you can see where every volcano is and how long ago it last erupted.</p>
<h2 id="types">Types of Philippine volcanoes</h2>
<p>The most common types in the Philippine part of the list are {E(top_types(S))}. Stratovolcanoes like Mayon and Bulusan are steep cones of ash and lava; calderas like Taal are collapsed craters often filled by lakes;
submarine volcanoes lie off the coasts and can only be seen on the map. Use the type buttons to filter the map and the 3D globe.</p>'''


def _ph_faq(S):
    t0 = first(S['tall'])
    return [
        ('How many active volcanoes are in the Philippines?', f'The Smithsonian Global Volcanism Program lists {S["N"](S["n"])} Philippine volcanoes active in the last 11,700 years. PHIVOLCS keeps its own official list of active and potentially active volcanoes, which uses slightly different rules.'),
        ('What is the highest volcano in the Philippines?', f'{t0["n"]}, at {S["E"](t0["el"])} according to the Smithsonian list.' if t0 else 'See the table above.'),
        ('Which Philippine volcano is the most active?', 'Mayon in Albay has erupted more often than any other volcano in the country in recorded history. Taal and Kanlaon have also been very restless in recent years.'),
        ('What do PHIVOLCS alert levels mean?', 'Alert Level 0 means normal. Levels 1 to 3 mean increasing unrest, from low-level activity to magma close to the surface. Level 4 means a hazardous eruption is possible within hours or days, and Level 5 means a hazardous eruption is under way.'),
        ('Is Taal a caldera or a volcano island?', 'Both: Taal Volcano Island stands inside Taal Lake, which fills a large caldera formed by past explosive eruptions. The Smithsonian list records Taal as one volcano.'),
        ('Where can I get eruption warnings for my area?', 'Follow PHIVOLCS bulletins and your local disaster risk reduction office. This page is a reference map, not a warning service.'),
    ]


# ======================================================================== New Zealand
def _nz_art(S):
    t0 = first(S['tall'])
    off = sum(1 for r in S['mine'] if r['lat'] > -34.5)
    rp, tg, wi = ly_of(S, 'Ruapehu'), ly_of(S, 'Tongariro'), ly_of(S, 'Whakaari/White Island', 'White Island', 'Whakaari')
    return f'''<h2 id="where">New Zealand’s volcanoes from the Kermadecs to Auckland</h2>
<p>The Smithsonian list includes {S["N"](S["n"])} New Zealand volcanoes active in the last 11,700 years. About {S["N"](off)} of them lie north of the mainland along the Kermadec arc,
many of them seamounts that never break the surface. On land the action is concentrated in the North Island: the Taupō Volcanic Zone from Ruapehu to Whakaari / White Island,
the solitary cone of Taranaki in the west, the Auckland Volcanic Field under the country’s largest city, and Northland’s older fields.</p>
<h2 id="tallest">Highest volcanoes in New Zealand</h2>
<p>{(E(t0["n"]) + " is the highest at " + E(S["E"](t0["el"])) + (", which also makes it the highest point of the North Island." if "ruapehu" in t0["n"].lower() else ".")) if t0 else ""}
Ruapehu’s summit holds a hot crater lake; its eruptions in 1995 and 1996 closed ski fields and airports{" (latest entry in the list: " + E(rp) + ")" if rp else ""}.
Tongariro, next door, erupted from the Te Maari craters in 2012{" (latest entry: " + E(tg) + ")" if tg else ""}.</p>
<h2 id="taupo">Taupō and the calderas</h2>
<p>Lake Taupō is not a crater on top of a mountain but a caldera — the hole left after enormous eruptions emptied the magma chamber beneath it. The Oruanui eruption about 25,500 years ago was one of the largest on Earth in the last 100,000 years,
and the Taupō eruption about 1,800 years ago covered much of the central North Island in pumice. Okataina, Rotorua and other calderas sit nearby, which is why the region is full of geothermal fields.</p>
<h2 id="alert">GeoNet volcanic alert levels</h2>
<p>GeoNet, operated by Earth Sciences New Zealand (formerly GNS Science), monitors New Zealand volcanoes and sets Volcanic Alert Levels from 0 (no unrest) to 5 (major eruption). After the eruption of
Whakaari / White Island on 9 December 2019{" (latest entry: " + E(wi) + ")" if wi else ""}, the alert level became one of the most watched numbers in the country. Use GeoNet for current levels; this page is a reference map built from the Smithsonian list.</p>
<h2 id="types">Volcano types in New Zealand</h2>
<p>The most common types here are {E(top_types(S))}. The Auckland Volcanic Field alone has about 53 small volcanoes — scoria cones, explosion craters and lava flows — and the youngest, Rangitoto, rose from the sea about 600 years ago.
Filter the map by type to see how differently the cones of the Kermadec arc, the stratovolcanoes of the central plateau and the Auckland field are spread out.</p>'''


def _nz_faq(S):
    t0 = first(S['tall'])
    return [
        ('How many volcanoes does New Zealand have?', f'The Smithsonian list counts {S["N"](S["n"])} New Zealand volcanoes active in the last 11,700 years, including the Kermadec seamounts. The Auckland Volcanic Field counts as one entry even though it has about 53 separate volcanoes.'),
        ('What is the highest volcano in New Zealand?', f'{t0["n"]} at {S["E"](t0["el"])}.' if t0 else 'See the table above.'),
        ('Is Auckland built on a volcano?', 'Yes. The city sits on the Auckland Volcanic Field. The field is considered active: a future eruption is expected to start in a new place rather than at an existing cone.'),
        ('What does a Volcanic Alert Level 2 mean?', 'On the GeoNet scale, Level 2 means moderate to heightened volcanic unrest. Eruptions are still possible at this level. Levels 3 to 5 are used once an eruption is happening.'),
        ('Is Taupō a supervolcano?', 'Taupō has produced super-eruptions in the past, including the Oruanui eruption about 25,500 years ago. Most of its eruptions since then have been much smaller.'),
        ('Where can I check live volcano activity in New Zealand?', 'GeoNet publishes the current alert levels, volcano cameras and bulletins. This page shows the long-term Smithsonian catalogue, refreshed weekly.'),
    ]


# ======================================================================== India
def _in_art(S):
    names = ', '.join(r['n'] for r in sorted(S['mine'], key=lambda r: r['n']))
    bi = ly_of(S, 'Barren Island')
    near = [p for p, (n, top) in S['per'][:12] if p in ('Indonesia', 'Burma (Myanmar)', 'Myanmar', 'Pakistan', 'Iran', 'China', 'Philippines')]
    ido = next((x for x in S['per'] if x[0] == 'Indonesia'), None)
    return f'''<h2 id="where">How many volcanoes does India have?</h2>
<p>Very few. The Smithsonian list of volcanoes active in the last 11,700 years has {S["N"](S["n"])} {pl(S["n"], "entry", "entries")} for India: {E(names)}.
Both are islands in the Andaman Sea, far from the mainland, on the boundary where the India plate slides under the Burma microplate. The same plate boundary continues south into Sumatra, which explains why the closest busy volcanoes to India are in Indonesia.</p>
<h2 id="barren">Barren Island, India’s only confirmed active volcano</h2>
<p>Barren Island lies roughly 140 km north-east of Port Blair. After a long quiet period following an eruption recorded in 1787, it became active again in 1991 and has erupted many times since{" — the latest year in the Smithsonian list is " + E(bi) if bi else ""}.
The island is uninhabited and landing on it is not allowed, but tour boats from the Andamans sometimes sail past. Narcondam, further north, is a steep forested island volcano with no confirmed historical eruption.</p>
<h2 id="deccan">What about the Deccan Traps and the mud volcanoes?</h2>
<p>The Deccan Traps of Maharashtra and central India are huge layers of basalt from eruptions about 66 million years ago. They are volcanic rock, but they are far too old to appear in a list of active volcanoes.
The “mud volcanoes” of Baratang Island in the Andamans bubble with gas and mud, not molten rock, so they are not counted either.</p>
<h2 id="near">Active volcanoes near India</h2>
<p>Turn on the 3D globe and look east: Indonesia has {S["N"](ido[1][0]) if ido else "many"} volcanoes in the list, the {ordinal(S["rank"].get("Indonesia", 0))} largest count of any country.
The ash layer of the Toba super-eruption in Sumatra, about 74,000 years ago, has been found in sediments across the Indian subcontinent. To the west, volcanoes in Iran and Pakistan’s Balochistan region also appear on the map.
The buttons above the map jump straight to Barren Island and Narcondam.</p>
<h2 id="read">How to use this map</h2>
<p>Every dot is one volcano from the Smithsonian “Volcanoes of the World” list. The colour shows the type group and the size grows with height. Tap a dot to see its name, country, type, elevation and the last year an eruption was recorded.
For earthquakes in India and nearby, the National Center for Seismology is the official source — see our live earthquake map.</p>'''


def _in_faq(S):
    return [
        ('Does India have an active volcano?', 'Yes, one confirmed: Barren Island in the Andaman Sea, part of the Andaman and Nicobar Islands. It has erupted repeatedly since 1991.'),
        ('How many volcanoes are there in India?', f'The Smithsonian list of volcanoes active in the last 11,700 years includes {S["N"](S["n"])} for India — Barren Island and Narcondam, both in the Andaman Sea.'),
        ('Is Narcondam Island an active volcano?', 'Narcondam is a young volcanic island, but no eruption has been recorded in history. Scientists describe it as dormant.'),
        ('Can tourists visit Barren Island?', 'Landing on the island is not allowed. Some boat tours and diving trips from the Andaman Islands go close to it.'),
        ('Are the Deccan Traps volcanoes?', 'They are the remains of enormous lava eruptions about 66 million years ago. There are no active volcanoes in the Deccan today.'),
        ('Which is the nearest big active volcano to India?', 'The nearest frequently erupting volcanoes are in Indonesia, especially on Sumatra and in the Sunda arc. Use the 3D globe to see them east of the Andaman Islands.'),
    ]


# ======================================================================== World (English)
def _en_extra(S, table):
    rows = [(p, S['N'](n), (f'{top["n"]} ({S["E"](top["el"])})' if top else '—')) for p, (n, top) in S['per'][:20] if p != 'Undersea Features']
    return ('<section class="card" id="countries"><h2>Countries with the most volcanoes</h2>'
            '<p>Volcanoes on a border are counted for every country they touch. “Undersea Features” in the source (volcanoes in international waters) are left out of this table.</p>'
            + table(['Country', 'Volcanoes', 'Highest'], rows[:15], (1,)) + '</section>\n')


def _en_art(S):
    t0, t1 = first(S['tall']), first(S['tall'], 1)
    c1 = S['per'][0] if S['per'] else None
    return f'''<h2 id="world">The world’s volcanoes on one map</h2>
<p>The Smithsonian Global Volcanism Program keeps the reference list of volcanoes that have been active during the Holocene, the last 11,700 years. This map shows all {S["N"](S["n"])} of them.
{S["N"](S["n1900"])} have a dated eruption in 1900 or later and {S["N"](S["n2000"])} since the year 2000. {(E(c1[0]) + " has the most entries (" + S["N"](c1[1][0]) + ").") if c1 else ""}
The pattern is easy to see on the 3D globe: a horseshoe of volcanoes around the Pacific, a chain through Indonesia, the East African Rift, Iceland on the Mid-Atlantic Ridge and a few hotspots in the middle of plates, such as Hawaii.</p>
<h2 id="ring">The Ring of Fire</h2>
<p>Around the Pacific Ocean, oceanic plates sink beneath their neighbours. Water released from the sinking plate melts the rock above it, and the magma rises to build long arcs of volcanoes — the Andes, Central America, the Cascades, Alaska, Kamchatka, Japan, the Philippines and New Zealand.
Most of the stratovolcanoes on the map are in these arcs, and so are most of the large explosive eruptions in history.</p>
<h2 id="highest">Highest volcanoes on Earth</h2>
<p>{("By elevation above sea level, " + E(t0["n"]) + " (" + E(t0["cl"]) + ", " + E(S["E"](t0["el"])) + ") is the highest volcano in the list, followed by " + E(t1["n"]) + " (" + E(S["E"](t1["el"])) + ").") if t0 and t1 else ""}
The top of the table is filled with Andean volcanoes, because the Andes are a high plateau to start with. If you measure from the base instead, Mauna Kea in Hawaii rises more than 10,000 m from the Pacific floor and is taller than Everest.</p>
<h2 id="types">How volcano types differ</h2>
<p><b>Stratovolcanoes</b> are steep cones built from alternating layers of lava and ash; their sticky magma traps gas and can explode. <b>Shield volcanoes</b> are broad and gentle, built from runny basalt lava that travels far.
<b>Calderas</b> are large depressions left when a magma chamber empties in a big eruption and the roof collapses. <b>Volcanic fields</b> are clusters of small cones, maars and lava flows, each often erupting only once.
<b>Submarine volcanoes</b> lie below sea level and are known from sonar surveys or floating pumice. The most common types worldwide are {E(top_types(S, 4))}.</p>
<h2 id="vei">How big eruptions are measured</h2>
<p>Eruption size is usually given on the Volcanic Explosivity Index (VEI), from 0 to 8. Each step up means roughly ten times more erupted material. Pinatubo in 1991 was a VEI 6; Tambora in Indonesia in 1815 was a VEI 7 and caused the “year without a summer” in Europe and North America.
This map does not show VEI, but each volcano’s Smithsonian page, linked from the card, lists its known eruptions with their VEI.</p>'''


def _en_faq(S):
    t0 = first(S['tall'])
    c1 = S['per'][0] if S['per'] else None
    return [
        ('How many active volcanoes are there in the world?', f'The Smithsonian list counts {S["N"](S["n"])} volcanoes active in the last 11,700 years. In a typical year around 50 to 70 of them erupt; {S["N"](S["n2000"])} have erupted at least once since 2000.'),
        ('What is the highest volcano in the world?', f'{t0["n"]} on the {t0["cl"]} border area is the highest in the list at {S["E"](t0["el"])}.' if t0 and '/' in t0['cl'] else (f'{t0["n"]} in {t0["cl"]}, at {S["E"](t0["el"])}.' if t0 else 'See the table above.')),
        ('Which country has the most volcanoes?', f'In the Smithsonian list it is {c1[0]}, with {S["N"](c1[1][0])} volcanoes.' if c1 else 'See the country table above.'),
        ('What counts as an active volcano?', 'There is no single definition. The Smithsonian list includes every volcano with an eruption, or strong signs of one, in the last 11,700 years. National agencies may use different rules, so their counts can differ.'),
        ('What is the difference between a stratovolcano and a shield volcano?', 'A stratovolcano is steep and built from layers of sticky lava and ash, so its eruptions are often explosive. A shield volcano is wide and gently sloping, built from fluid lava that flows long distances.'),
        ('Is this a live eruption map?', 'No. It shows the reference list of volcanoes and their last known eruptions, refreshed weekly. For current eruptions follow your national volcano observatory.'),
        ('Can I use the data?', 'The volcano data come from the Smithsonian Global Volcanism Program and are released under CC0. Please cite the Volcanoes of the World database as shown at the bottom of this page.'),
    ]


# ======================================================================== 日本
def _jp_art(S):
    t0 = first(S['tall'])
    fj, sk, on = ly_of(S, 'Fujisan', 'Fuji'), ly_of(S, 'Sakurajima', 'Aira'), ly_of(S, 'Ontakesan', 'On-take')
    return f'''<h2 id="kazu">日本の火山はいくつ？ 気象庁とGVPの数え方の違い</h2>
<p>気象庁は「おおむね過去1万年以内に噴火した火山と、現在活発な噴気活動のある火山」を活火山とし、現在111の活火山を選んでいます。そのうち50火山は24時間体制で監視する常時観測火山です。
この地図が使う米国スミソニアン研究所の火山リスト（GVP）では、日本の火山は{S["N"](S["n"])}件。過去1万1700年間（完新世）の活動を基準にし、海底火山や、いくつかの火山をまとめて1件として数えるなど、基準が少し異なるため数は一致しません。
そのうち1900年以降に噴火の記録があるのは{S["N"](S["n1900"])}件、2000年以降は{S["N"](S["n2000"])}件です。</p>
<h2 id="takai">日本で一番高い火山</h2>
<p>{("標高で一番高いのは" + E(t0["n"]) + "（" + E(S["E"](t0["el"])) + "）。") if t0 else ""}富士山の最後の噴火は1707年12月〜1708年1月の宝永噴火で（表では終わった年の1708年）、江戸にも火山灰が降りました。
上の表は標高順、その下の表は最後の噴火が新しい順です。3D表示に切り替えると、千島列島から北海道、東北、伊豆・小笠原、九州、南西諸島へと続く火山の列が一目で分かります。</p>
<h2 id="level">噴火警戒レベルの読み方</h2>
<p>気象庁は常時観測火山などに噴火警戒レベルを設けています。レベル1「活火山であることに留意」、レベル2「火口周辺規制」、レベル3「入山規制」、レベル4「高齢者等避難」、レベル5「避難」です。
登山の前には、気象庁の火山登山者向け情報と、地元自治体の規制を必ず確認してください。このページは火山の位置と過去の噴火年を調べるための参考地図で、警報は出しません。</p>
<h2 id="shurui">火山の種類と日本の火山</h2>
<p>日本の火山で多い種類は{E(top_types(S, 3, "、"))}です。富士山のような円すい形の成層火山は、溶岩と火山灰が交互に積み重なってできます。阿蘇や支笏、洞爺のようなカルデラは、大噴火でマグマが抜けて地面が陥没した大きなくぼ地です。
伊豆・小笠原の海には、普段は見えない海底火山が並んでいます。地図の上のボタンで種類ごとに絞り込めます。</p>
<h2 id="saikin">近年の主な噴火</h2>
<p>2014年9月の御嶽山の噴火{("（リスト上の最後の噴火年：" + E(on) + "）") if on else ""}では、紅葉シーズンの登山者が巻き込まれ、戦後最悪の火山災害になりました。桜島{("（" + E(sk) + "）") if sk else ""}は今も頻繁に噴火し、鹿児島市に火山灰を降らせています。
小笠原の西之島は2013年からの噴火で島が大きく広がりました。各火山のカードの「スミソニアンGVPの火山ページ」から、過去の噴火の一覧（英語）を見られます。</p>'''


def _jp_faq(S):
    t0 = first(S['tall'])
    return [
        ('日本の活火山はいくつありますか？', f'気象庁が選定する活火山は111です。この地図の元データ（スミソニアン研究所GVP）では日本の火山は{S["N"](S["n"])}件で、数え方が違うため一致しません。'),
        ('日本で一番高い火山はどこですか？', f'{t0["n"]}で、標高は{S["E"](t0["el"])}です。' if t0 else '上の標高順の表をご覧ください。'),
        ('富士山は活火山ですか？', 'はい。気象庁の活火山で、常時観測火山の一つです。最後の噴火は1707年12月〜1708年1月の宝永噴火です。'),
        ('噴火警戒レベルはどこで確認できますか？', '気象庁のホームページの「噴火警報・予報」で、火山ごとの最新のレベルを確認できます。このページは参考用の地図で、週に1回データを更新します。'),
        ('カルデラとは何ですか？', '大きな噴火でマグマだまりが空になり、地面が陥没してできた大きなくぼ地です。阿蘇山や十和田湖、支笏湖などが代表例です。'),
        ('地図の火山名が英語なのはなぜですか？', '元データのスミソニアン研究所のリストの表記をそのまま使っているためです。国名・種類・項目名は日本語で表示しています。'),
        ('海底火山も載っていますか？', f'はい。日本の海域の海底火山もリストに含まれ、地図では青い点で表示します（日本の{S["N"](S["n"])}件のうち{S["N"](S["nsub"])}件）。'),
    ]


# ======================================================================== 中国
def _zh_art(S):
    t0 = first(S['tall'])
    cb, wd = ly_of(S, 'Changbaishan'), ly_of(S, 'Wudalianchi')
    return f'''<h2 id="fenbu">中国的火山分布在哪里</h2>
<p>美国史密森尼学会“全球火山计划”（GVP）的全新世火山名录（过去约11700年内有活动的火山）中，与中国有关的火山共{S["N"](S["n"])}座。
它们主要分布在东北（长白山、五大连池、镜泊湖、龙岗）、云南腾冲、海南岛北部和雷州半岛、青藏高原与新疆、以及中国台湾北部的大屯火山群。
其中1900年以后有喷发记录的有{S["N"](S["n1900"])}座。切换到 3D 地球，可以看到这些火山与环太平洋火山带的位置关系。</p>
<h2 id="zuigao">名录里最高的是哪座火山</h2>
<p>{("名录中海拔最高的是" + E(t0["n"]) + "（" + E(S["E"](t0["el"])) + "）。") if t0 else ""}上方第一张表按海拔排序，第二张表按最近一次喷发年份排序。火山名称保留名录原文（拼音或英文），类型和国家用中文显示。</p>
<h2 id="changbai">长白山天池与“千年大喷发”</h2>
<p>长白山天池火山位于中朝边境，山顶的天池是一个火山口湖。公元946年前后，这里发生了过去两千年里全球规模最大的喷发之一，火山灰一直飘落到日本北部{("（名录中长白山最近一次喷发的年份：" + E(cb) + "）") if cb else ""}。
五大连池的老黑山和火烧山在1719年至1721年间喷发，熔岩堵塞河道形成了五个相连的湖泊{("（名录中五大连池最近一次喷发的年份：" + E(wd) + "）") if wd else ""}，如今是世界地质公园。</p>
<h2 id="leixing">火山类型有什么区别</h2>
<p>中国的火山以{E(top_types(S, 3, "、"))}为多。层状火山由熔岩和火山灰一层层堆积而成，坡度陡；盾状火山由流动性强的玄武岩熔岩形成，坡度平缓；
火山群是一片区域内许多小火山锥、玛珥湖和熔岩流的集合，海南的马鞍岭、云南腾冲都属于这一类；破火山口则是大喷发后岩浆房被掏空、地面塌陷形成的大洼地。</p>
<h2 id="jiance">谁在监测中国的火山</h2>
<p>中国地震局及其下属机构在长白山、腾冲等重点火山区设有观测站，监测地震、地面形变和气体变化。本页是参考用的火山分布图，资料每周更新一次，不发布预警；如需权威信息，请以中国地震局等官方发布为准。</p>'''


def _zh_faq(S):
    t0 = first(S['tall'])
    return [
        ('中国有多少座活火山？', f'史密森尼学会GVP名录中与中国有关的全新世火山共{S["N"](S["n"])}座（含中国台湾）。国内资料对“活火山”的定义不完全相同，数量会有差异。'),
        ('中国海拔最高的火山是哪座？', f'名录中是{t0["n"]}，海拔{S["E"](t0["el"])}。' if t0 else '请看上方按海拔排序的表格。'),
        ('长白山还会喷发吗？', '长白山天池火山被认为是有喷发危险的活火山，中国地震局设有专门的火山观测站长期监测。目前没有喷发迹象。'),
        ('五大连池火山最近一次喷发是什么时候？', '五大连池的老黑山和火烧山在1719年至1721年间喷发，这是中国大陆有文字记载的较近一次火山喷发。'),
        ('层状火山和盾状火山有什么区别？', '层状火山坡陡，由黏稠的熔岩和火山灰交替堆积，常有爆炸式喷发；盾状火山坡缓，由流动的玄武岩熔岩形成，喷发通常比较平稳。'),
        ('地图上的火山名称为什么不是中文？', '名称直接采用史密森尼学会名录的原文，方便与原始资料对照；国家、类型和表头等都用中文显示。'),
    ]


# ======================================================================== Türkiye
def _tr_art(S):
    t0 = first(S['tall'])
    return f'''<h2 id="nerede">Türkiye’de volkanlar nerede?</h2>
<p>Smithsonian Enstitüsü’nün Küresel Volkanizma Programı (GVP), son 11.700 yılda etkinlik gösteren volkanları listeler. Bu listede Türkiye’den {S["N"](S["n"])} volkan yer alıyor.
Çoğu üç bölgede toplanır: Kapadokya ve Orta Anadolu (Erciyes, Hasan Dağı, Göllüdağ, Acıgöl), Doğu Anadolu (Ağrı Dağı, Tendürek, Süphan, Nemrut) ve Ege’de Kula volkan alanı.
Arap levhasının Avrasya’ya doğru itmesi ve Anadolu’nun batıya kayması kabuğu inceltip çatlatır; magma bu zayıf yerlerden yükselir.</p>
<h2 id="yuksek">Ağrı, Erciyes ve öteki yüksek volkanlar</h2>
<p>{("Listede en yüksek olan " + E(t0["n"]) + " (" + E(S["E"](t0["el"])) + ").") if t0 else ""} Ağrı Dağı aynı zamanda Türkiye’nin en yüksek dağıdır. Yukarıdaki ilk tablo rakıma, ikinci tablo bilinen son püskürme yılına göre sıralanmıştır.
Volkan adları kaynaktaki gibi Latin harfleriyle (çoğu Türkçe adıyla) bırakıldı; tür, ülke ve tablo başlıkları Türkçedir.</p>
<h2 id="kapadokya">Kapadokya’nın peri bacaları nasıl oluştu?</h2>
<p>Erciyes, Hasan Dağı ve çevresindeki volkanlardan milyonlarca yıl boyunca çıkan kül ve süngertaşı, kalın tüf katmanları halinde birikti. Rüzgâr ve yağmur yumuşak tüfü aşındırırken üstteki sert kaya parçaları şapka gibi kaldı ve peri bacaları ortaya çıktı.
Bazı araştırmacılar, Çatalhöyük’teki yaklaşık 9.000 yıllık bir duvar resminin Hasan Dağı’nın bir püskürmesini gösterdiğini düşünüyor.</p>
<h2 id="turler">Volkan türleri arasındaki fark</h2>
<p>Türkiye’de en sık görülen türler {E(top_types(S, 3, ", "))}. Stratovolkanlar (tabakalı volkanlar) lav ve kül katmanlarından oluşan dik konilerdir; Erciyes ve Ağrı bu türe örnektir.
Kalderalar büyük bir püskürmeden sonra magma odası boşalınca çöken geniş çanaklardır — Nemrut’un krater gölü böyle bir kalderanın içindedir. Kula gibi volkan alanları ise çok sayıda küçük koni ve lav akıntısından oluşur.
Haritanın üstündeki düğmelerle türlere göre süzebilirsiniz.</p>
<h2 id="risk">Türkiye’de volkan riski ve resmi bilgi</h2>
<p>Son yüzyıllarda Türkiye volkanlarında büyük bir püskürme kaydedilmedi, ancak Nemrut ve Tendürek gibi bazı volkanlarda hâlâ sıcak gaz çıkışı ve kaplıcalar bulunur. Volkanlar Maden Tetkik ve Arama Genel Müdürlüğü (MTA) ve üniversitelerce incelenir;
afet ve acil durum duyuruları için AFAD’ı takip edin. Bu sayfa haftada bir güncellenen bir başvuru haritasıdır, uyarı yayımlamaz.</p>'''


def _tr_faq(S):
    t0 = first(S['tall'])
    return [
        ('Türkiye’de aktif volkan var mı?', f'Smithsonian GVP listesinde son 11.700 yılda etkinlik gösteren, Türkiye’deki {S["N"](S["n"])} volkan yer alıyor. Bugün püsküren bir volkan yok; Nemrut ve Tendürek gibi bazılarında gaz çıkışı sürüyor.'),
        ('Türkiye’nin en yüksek volkanı hangisi?', f'Listede {t0["n"]}, rakımı {S["E"](t0["el"])}.' if t0 else 'Yukarıdaki rakım tablosuna bakın.'),
        ('Ağrı Dağı bir volkan mı?', 'Evet. Ağrı Dağı bir stratovolkandır ve Türkiye’nin en yüksek noktasıdır.' + (f' Smithsonian listesinde bilinen son püskürme yılı {ly_of(S, "Ararat", "Agri Dagi")} olarak geçer.' if ly_of(S, "Ararat", "Agri Dagi") else '')),
        ('Nemrut Krater Gölü nasıl oluştu?', 'Nemrut Dağı’nın tepesindeki büyük kaldera, eski püskürmelerden sonra çöken zirvede oluştu; içinde bir soğuk ve bir sıcak göl bulunur.'),
        ('Erciyes Dağı patlar mı?', 'Erciyes uzun süredir sessiz bir stratovolkandır. Bilim insanları Orta Anadolu volkanlarını izlemeyi sürdürüyor; yakın bir püskürme belirtisi bildirilmedi.'),
        ('Haritadaki volkan adları neden Türkçe değil?', 'Adlar kaynak listedeki yazımla gösteriliyor; Türk volkanlarının çoğu zaten Türkçe adlarıyla yazılmıştır. Ülke, tür ve başlıklar Türkçedir.'),
    ]


# ======================================================================== 쪽 묶음
def _en_page(cc, **kw):
    d = dict(th=TH_EN, src=SRC_EN, cc0=CC0_EN, cite_lb='Please cite:', toc_h='On this page', faq_h='Frequently asked questions',
             filter_lb='Show', dot_note='bigger dot = higher volcano', ds_vars=['volcano name', 'country', 'primary volcano type', 'elevation (m)', 'last known eruption year', 'latitude', 'longitude'])
    d.update(kw)
    return d


PAGES = {
 'us': _en_page('us', th=['Volcano', 'Type', 'Summit', 'Latest eruption'], title='US Volcano Map – Active Volcanoes in the United States', label='US volcano map',
    desc='Map of every US volcano active in the last 11,700 years (Smithsonian GVP): Alaska, Hawaii, the Cascades and Yellowstone. Tallest volcanoes, last eruptions, types, 3D globe.',
    h1='<b>Volcanoes</b> in the United States', sub='Every US volcano from the Smithsonian list – where it is, how high it is and when it last erupted.',
    app_name='US volcano map', tall_h='Fly to the highest peaks', tall_note='Tap a name to fly to it on the map or globe.',
    t1_h='Tallest volcanoes in the United States', t1_p=lambda S: f'The {min(15, len(S["tall"]))} highest of the {S["N"](S["n"])} US volcanoes in the Smithsonian list, by summit elevation above sea level.',
    t2_h='US volcanoes with the most recent eruptions', t2_p=lambda S: f'Sorted by the year of the last known eruption. {S["N"](S["n2000"])} US volcanoes have erupted since 2000.',
    toc=[('tallest-table', 'Tallest US volcanoes (table)'), ('recent', 'Most recent eruptions'), ('where', 'Where the volcanoes are'), ('tallest', 'The tallest US volcanoes'),
         ('watch', 'Alert levels and observatories'), ('types', 'Volcano types'), ('read', 'How to read the map'), ('faq', 'FAQ')],
    by=lambda S: [('Made by', 'Hong Life Calculators'), ('Data', 'Smithsonian GVP'), ('Updated', S['fetched'])],
    art=_us_art, faq=_us_faq, links=links_en('us', 'Live earthquake map of the US', 'Northern Lights forecast'),
    ds_name='Holocene volcanoes of the United States (Smithsonian GVP)', ds_space='United States',
    ds_desc=lambda S: f'Locations, elevations, primary types and last known eruption years of the {S["n"]} United States volcanoes in the Smithsonian Global Volcanism Program Volcanoes of the World database (version {S["ver"]}), shown on a map and 3D globe.',
    ds_kw=['volcanoes', 'United States', 'Alaska', 'Hawaii', 'Cascades', 'volcano map']),
 'ca': _en_page('ca', th=['Name', 'Kind of volcano', 'Height', 'Last dated eruption'], title='Volcanoes in Canada – Map of Canadian Volcanoes', label='Volcanoes in Canada',
    desc='Where are Canada’s volcanoes? Map of the Garibaldi belt, northern BC and Yukon volcanoes from the Smithsonian list, with the highest peaks, last eruptions and a 3D globe.',
    h1='<b>Volcanoes</b> in Canada', sub='The Canadian volcanoes in the Smithsonian list – mostly in British Columbia and Yukon – with height, type and last eruption.',
    app_name='Volcanoes in Canada', tall_h='Jump to the highest', tall_note='Tap a volcano to centre it on the map or the 3D globe.',
    t1_h='Highest volcanoes in Canada', t1_p=lambda S: f'{S["N"](S["n"])} Canadian volcanoes are in the Smithsonian list; here are the highest by summit elevation.',
    t2_h='Canadian volcanoes by most recent eruption', t2_p=lambda S: 'Most Canadian eruptions are prehistoric and were dated by geologists, so many years in this table are approximate.',
    toc=[('highest', 'Highest volcanoes (table)'), ('latest', 'Latest eruptions (table)'), ('where', 'Where Canada’s volcanoes are'), ('tallest', 'Highest volcanoes'),
         ('recent', 'Most recent eruptions'), ('watch', 'Who monitors them'), ('types', 'Types of volcanoes'), ('faq', 'FAQ')],
    by=lambda S: [('Made by', 'Hong Life Calculators'), ('Source', 'Smithsonian Global Volcanism Program'), ('Data copied', S['fetched'])],
    art=_ca_art, faq=_ca_faq, links=links_en('ca', 'Earthquakes near me in Canada', 'Northern Lights tonight in Canada'),
    ds_name='Holocene volcanoes of Canada (Smithsonian GVP)', ds_space='Canada',
    ds_desc=lambda S: f'Map and tables of the {S["n"]} Canadian volcanoes in the Smithsonian Global Volcanism Program Holocene list (version {S["ver"]}): location, elevation, type and last known eruption.',
    ds_kw=['volcanoes', 'Canada', 'British Columbia', 'Garibaldi Volcanic Belt', 'volcano map']),
 'ph': _en_page('ph', th=['Volcano', 'Volcano type', 'Elevation', 'Most recent eruption'], title='Volcanoes in the Philippines – Map and List of Active Volcanoes', label='Volcanoes in the Philippines',
    desc='Map of active volcanoes in the Philippines from the Smithsonian list: Mayon, Taal, Pinatubo, Kanlaon and more, with heights, last eruptions, types and a 3D globe.',
    h1='<b>Volcanoes</b> in the Philippines', sub='Mayon, Taal, Kanlaon and every other Philippine volcano on one map – height, type and last eruption.',
    app_name='Philippine volcano map', tall_h='Go to a volcano', tall_note='Tap a name to jump to that volcano.',
    t1_h='Highest volcanoes in the Philippines', t1_p=lambda S: f'Top of the {S["N"](S["n"])} Philippine volcanoes in the Smithsonian list, by summit elevation.',
    t2_h='Philippine volcanoes that erupted most recently', t2_p=lambda S: f'{S["N"](S["n1900"])} Philippine volcanoes have a recorded eruption since 1900. This list is sorted by the latest year.',
    toc=[('highest', 'Highest volcanoes'), ('recent', 'Recent eruptions'), ('where', 'Why so many volcanoes'), ('tallest', 'Highest peaks'),
         ('famous', 'Mayon, Taal, Pinatubo, Kanlaon'), ('alert', 'PHIVOLCS alert levels'), ('types', 'Volcano types'), ('faq', 'FAQ')],
    by=lambda S: [('By', 'Hong Life Calculators'), ('Volcano list', 'Smithsonian GVP'), ('As of', S['fetched'])],
    art=_ph_art, faq=_ph_faq, links=links_en('ph', 'Earthquake map of the Philippines'),
    ds_name='Holocene volcanoes of the Philippines (Smithsonian GVP)', ds_space='Philippines',
    ds_desc=lambda S: f'The {S["n"]} Philippine volcanoes of the Smithsonian Global Volcanism Program Volcanoes of the World database (version {S["ver"]}) with coordinates, elevation, primary type and last known eruption.',
    ds_kw=['volcanoes', 'Philippines', 'Mayon', 'Taal', 'Pinatubo', 'active volcanoes']),
 'nz': _en_page('nz', th=['Peak', 'Form', 'Height above sea', 'Last eruption on record'], title='NZ Volcano Map – Active Volcanoes in New Zealand', label='NZ volcano map',
    desc='New Zealand’s volcanoes on a map: Ruapehu, Tongariro, Taupō, Whakaari / White Island, Taranaki, Auckland and the Kermadecs. Heights, last eruptions, types, 3D globe.',
    h1='<b>Volcanoes</b> of New Zealand', sub='From the Kermadec arc to Auckland – every NZ volcano in the Smithsonian list with height, type and last eruption.',
    app_name='NZ volcano map', tall_h='Fly to a summit', tall_note='Tap one to fly there.',
    t1_h='Highest volcanoes in New Zealand', t1_p=lambda S: f'New Zealand has {S["N"](S["n"])} volcanoes in the Smithsonian list. These are the highest above sea level.',
    t2_h='NZ volcanoes with the latest eruptions', t2_p=lambda S: 'Sorted by the most recent eruption year in the list — the top rows are the volcanoes to know about before a hike.',
    toc=[('highest', 'Highest volcanoes'), ('latest', 'Latest eruptions'), ('where', 'Kermadecs to Auckland'), ('tallest', 'Ruapehu and Tongariro'),
         ('taupo', 'Taupō and the calderas'), ('alert', 'GeoNet alert levels'), ('types', 'Volcano types'), ('faq', 'FAQ')],
    by=lambda S: [('Made by', 'Hong Life Calculators'), ('List', 'Smithsonian GVP'), ('Last copied', S['fetched'])],
    art=_nz_art, faq=_nz_faq, links=links_en('nz', 'Earthquakes in New Zealand', 'Aurora australis forecast'),
    ds_name='Holocene volcanoes of New Zealand (Smithsonian GVP)', ds_space='New Zealand',
    ds_desc=lambda S: f'Location, elevation, type and last known eruption of the {S["n"]} New Zealand volcanoes in the Smithsonian Global Volcanism Program database (version {S["ver"]}), including the Kermadec arc.',
    ds_kw=['volcanoes', 'New Zealand', 'Taupo', 'Ruapehu', 'White Island', 'volcano map']),
 'in': _en_page('in', th=['Name', 'Category', 'Height', 'Eruption last seen'], title='Volcanoes in India – Barren Island and Volcanoes Near India', label='Volcanoes in India',
    desc='Does India have active volcanoes? Map of Barren Island and Narcondam in the Andaman Sea plus the active volcanoes near India, from the Smithsonian list, with a 3D globe.',
    h1='<b>Volcanoes</b> in and near India', sub='India’s two volcanoes in the Andaman Sea and the busy volcanic arcs next door – on a map and a 3D globe.',
    faq_h='Volcanoes in and near India: questions people ask',  # 공통 제목 바꾸기(patch_vary)가 India 를 소문자로 바꾸던 것
    app_name='Volcano map for India', tall_h='Go to India’s volcanoes', tall_note='Tap to jump to the volcano.', n_tall=10, n_recent=10,
    t1_h='Volcanoes of India', t1_p=lambda S: f'All {S["N"](S["n"])} Indian {pl(S["n"], "volcano", "volcanoes")} in the Smithsonian list.',
    t2_h='India’s volcanoes by latest eruption', t2_p=lambda S: 'The year of the most recent eruption recorded in the Smithsonian list.',
    toc=[('list', 'India’s volcanoes (table)'), ('latest', 'Latest eruptions'), ('where', 'How many volcanoes India has'), ('barren', 'Barren Island'),
         ('deccan', 'Deccan Traps and mud volcanoes'), ('near', 'Active volcanoes near India'), ('read', 'Using the map'), ('faq', 'FAQ')],
    by=lambda S: [('Prepared by', 'Hong Life Calculators'), ('Data', 'Smithsonian GVP'), ('Data date', S['fetched'])],
    art=_in_art, faq=_in_faq, links=links_en('in', 'Live earthquake map for India'),
    ds_name='Volcanoes of India (Smithsonian GVP)', ds_space='India',
    ds_desc=lambda S: f'The Indian entries of the Smithsonian Global Volcanism Program Holocene volcano list (version {S["ver"]}) — Barren Island and Narcondam — with location, elevation, type and last known eruption, plus nearby volcanoes on a map.',
    ds_kw=['volcanoes', 'India', 'Barren Island', 'Andaman', 'Narcondam']),
 'en': _en_page('en', title='Volcano Map – Active Volcanoes of the World on a 3D Globe', label='World volcano map',
    desc='Interactive world volcano map: all Holocene volcanoes from the Smithsonian list on a 3D globe, coloured by type. Tallest volcanoes, countries with the most volcanoes, last eruptions.',
    h1='World <b>volcano</b> map', sub='All the volcanoes active in the last 11,700 years on one map – filter by type, find the tallest, tap for details.',
    app_name='World volcano map', tall_h='Fly to the giants', tall_note='Tap a name to fly the globe to it.', n_tall=20,
    t1_h='Tallest volcanoes in the world', t1_p=lambda S: f'Highest of the {S["N"](S["n"])} volcanoes in the Smithsonian list, by elevation above sea level.',
    t2_h='Volcanoes with the most recent eruptions', t2_p=lambda S: 'The latest year with a known eruption in the Smithsonian list (refreshed weekly). Many of these volcanoes erupt every year.', n_recent=15,
    extra=_en_extra,
    toc=[('tallest', 'Tallest volcanoes'), ('recent', 'Recent eruptions'), ('countries', 'Countries with the most volcanoes'), ('world', 'All volcanoes on one map'),
         ('ring', 'The Ring of Fire'), ('highest', 'Highest volcanoes on Earth'), ('types', 'How volcano types differ'), ('vei', 'Eruption size (VEI)'), ('faq', 'FAQ')],
    by=lambda S: [('Made by', 'Hong Life Calculators'), ('Source', 'Smithsonian GVP'), ('Data refreshed', S['fetched'])],
    art=_en_art, faq=_en_faq, links=links_en('en', 'Earthquakes near me – live map', 'Aurora forecast'),
    ds_name='Holocene volcanoes of the world (Smithsonian GVP Volcanoes of the World)', ds_space='World',
    ds_desc=lambda S: f'All {S["n"]} volcanoes of the Smithsonian Global Volcanism Program Holocene list (version {S["ver"]}) with location, elevation, primary type and last known eruption, on an interactive map and 3D globe.',
    ds_kw=['volcanoes', 'volcano map', 'Holocene', 'Ring of Fire', 'Smithsonian']),
 'jp': dict(title='火山マップ – 日本の活火山一覧と高さ・最後の噴火（3D地球儀）', label='火山マップ',
    desc='日本と世界の火山を地図と3D地球儀で表示。スミソニアン研究所の火山リストから、標高の高い火山、最後の噴火が新しい火山、種類（成層火山・カルデラなど）を一覧で確認できます。',
    h1='<b>火山</b>マップ', sub='日本の火山を地図で――標高・種類・最後の噴火をひと目で。3D地球儀で世界の火山も。',
    app_name='火山マップ', filter_lb='表示', dot_note='点が大きいほど高い火山', tall_h='高い火山へ移動', tall_note='名前を押すと地図・地球儀がその火山へ移動します。',
    th=['火山', '種類', '標高', '最後の噴火'],
    t1_h='標高の高い日本の火山', t1_p=lambda S: f'スミソニアン研究所のリストにある日本の火山{S["N"](S["n"])}件のうち、標高が高い順です。',
    t2_h='最後の噴火が新しい日本の火山', t2_p=lambda S: f'最後に噴火した年が新しい順です。2000年以降に噴火した火山は{S["N"](S["n2000"])}件あります。',
    src='データ：米国スミソニアン研究所 世界火山計画（GVP）「Volcanoes of the World」完新世火山リスト――世界の{n}火山（第{ver}版、{date}。このページへの反映は{fetched}）。週に1回更新します。警報ではなく学術的な一覧です。',
    cite_lb='引用表記：', cc0='GVPのデータはCC0（権利放棄）で公開されています。',
    toc=[('takai-hyo', '高い火山（表）'), ('saikin-hyo', '最近噴火した火山（表）'), ('kazu', '日本の火山はいくつ？'), ('takai', '一番高い火山'),
         ('level', '噴火警戒レベル'), ('shurui', '火山の種類'), ('saikin', '近年の主な噴火'), ('faq', 'よくある質問')],
    toc_h='このページの内容', faq_h='よくある質問',
    by=lambda S: [('作成', 'Hong Life Calculators'), ('出典', 'スミソニアン研究所GVP'), ('データ更新', S['fetched'])],
    art=_jp_art, faq=_jp_faq, links=lambda: '<a href="/jp/jishin-map.html">地震情報マップ（リアルタイム）</a>',
    ds_name='日本の火山（スミソニアン研究所GVP 完新世火山リスト）', ds_space='日本',
    ds_desc=lambda S: f'スミソニアン研究所世界火山計画（GVP）のVolcanoes of the World（第{S["ver"]}版）に収録された日本の火山{S["n"]}件の位置・標高・種類・最後の噴火年を、地図と3D地球儀で表示します。',
    ds_vars=['火山名', '国', '種類', '標高（m）', '最後の噴火年', '緯度', '経度'], ds_kw=['火山', '活火山', '日本', '火山マップ', '噴火']),
 'zh': dict(title='火山地图 – 中国及全球活火山分布与喷发记录（3D 地球）', label='火山地图',
    desc='用地图和 3D 地球查看中国及全球火山分布：长白山、五大连池、腾冲等。依据史密森尼学会全球火山名录，列出海拔最高的火山、最近喷发的火山和火山类型。',
    h1='<b>火山</b>地图', sub='中国及全球火山一图看清——海拔、类型、最近一次喷发，支持 3D 地球。',
    app_name='火山地图', filter_lb='显示', dot_note='圆点越大火山越高', tall_h='转到最高的火山', tall_note='点击名称，地图或地球会转到该火山。',
    th=['火山', '类型', '海拔', '最近一次喷发'],
    t1_h='中国海拔最高的火山', t1_p=lambda S: f'史密森尼学会名录中与中国有关的{S["N"](S["n"])}座火山，按海拔从高到低排列。',
    t2_h='中国最近喷发过的火山', t2_p=lambda S: '按名录记录的最近一次喷发年份排序；较早的年份多为地质学方法测定的估计值。',
    src='数据来源：美国史密森尼学会全球火山计划（GVP）“Volcanoes of the World”全新世火山名录——全球{n}座火山（第{ver}版，{date}；本页于{fetched}更新）。每周更新一次。这是科学名录，不是预警服务。',
    cite_lb='引用格式：', cc0='GVP 数据以 CC0（放弃著作权）方式公开。',
    toc=[('zuigao-biao', '海拔最高的火山（表）'), ('zuijin-biao', '最近喷发的火山（表）'), ('fenbu', '中国火山分布'), ('zuigao', '最高的火山'),
         ('changbai', '长白山与五大连池'), ('leixing', '火山类型区别'), ('jiance', '谁在监测'), ('faq', '常见问题')],
    toc_h='本页内容', faq_h='常见问题',
    by=lambda S: [('制作', 'Hong Life Calculators'), ('数据', '史密森尼学会GVP'), ('更新日期', S['fetched'])],
    art=_zh_art, faq=_zh_faq, links=lambda: '<a href="/zh/dizhen-ditu.html">地震实时地图</a>',
    ds_name='中国的火山（史密森尼学会GVP全新世火山名录）', ds_space='中国',
    ds_desc=lambda S: f'史密森尼学会全球火山计划（GVP）Volcanoes of the World（第{S["ver"]}版）中与中国有关的{S["n"]}座火山的位置、海拔、类型和最近一次喷发年份，以地图和 3D 地球展示。',
    ds_vars=['火山名称', '国家', '类型', '海拔（米）', '最近一次喷发年份', '纬度', '经度'], ds_kw=['火山', '活火山', '中国', '火山地图', '长白山']),
 'tr': dict(title='Volkan Haritası – Türkiye’deki ve Dünyadaki Aktif Volkanlar', label='Volkan haritası',
    desc='Türkiye ve dünyadaki volkanlar harita ve 3D kürede: Ağrı, Erciyes, Hasan Dağı, Nemrut. Smithsonian listesine göre en yüksek volkanlar, son püskürmeler ve volkan türleri.',
    h1='<b>Volkan</b> haritası', sub='Türkiye’deki volkanlar tek haritada – rakım, tür ve bilinen son püskürme. Dünyanın volkanları 3D kürede.',
    app_name='Volkan haritası', filter_lb='Göster', dot_note='nokta ne kadar büyükse volkan o kadar yüksek', tall_h='Yüksek volkanlara git', tall_note='Bir volkan adına dokunun, harita ya da küre o volkana gider.',
    th=['Volkan', 'Tür', 'Rakım', 'Bilinen son püskürme'],
    t1_h='Türkiye’nin en yüksek volkanları', t1_p=lambda S: f'Smithsonian listesinde Türkiye’deki {S["N"](S["n"])} volkan, zirve rakımına göre sıralı.',
    t2_h='Türkiye’de en son etkinlik gösteren volkanlar', t2_p=lambda S: 'Bilinen son püskürme yılına göre sıralı. Eski yıllar jeolojik yöntemlerle tarihlendirilmiş yaklaşık değerlerdir.',
    src='Veri: Smithsonian Enstitüsü Küresel Volkanizma Programı (GVP), “Volcanoes of the World” Holosen listesi — dünyada {n} volkan (sürüm {ver}, {date}; bu sayfaya aktarım {fetched}). Liste haftada bir yenilenir. Bir uyarı servisi değil, bilimsel bir katalogdur.',
    cite_lb='Kaynak gösterimi:', cc0='GVP verileri CC0 (haklardan feragat) lisansıyla yayımlanır.',
    toc=[('yuksek-tablo', 'En yüksek volkanlar (tablo)'), ('son-tablo', 'Son püskürmeler (tablo)'), ('nerede', 'Türkiye’de volkanlar nerede?'), ('yuksek', 'En yüksek volkanlar'),
         ('kapadokya', 'Peri bacaları'), ('turler', 'Volkan türleri'), ('risk', 'Risk ve resmi bilgi'), ('faq', 'Sık sorulan sorular')],
    toc_h='Bu sayfada', faq_h='Sık sorulan sorular',
    by=lambda S: [('Hazırlayan', 'Hong Life Calculators'), ('Kaynak', 'Smithsonian GVP'), ('Güncelleme', S['fetched'])],
    art=_tr_art, faq=_tr_faq, links=lambda: '<a href="/tr/deprem-haritasi.html">Son depremler haritası</a>',
    ds_name='Türkiye’deki volkanlar (Smithsonian GVP Holosen listesi)', ds_space='Türkiye',
    ds_desc=lambda S: f'Smithsonian Küresel Volkanizma Programı Volcanoes of the World veritabanındaki (sürüm {S["ver"]}) {S["n"]} Türk volkanının konumu, rakımı, türü ve bilinen son püskürme yılı; harita ve 3D küre ile.',
    ds_vars=['volkan adı', 'ülke', 'tür', 'rakım (m)', 'son püskürme yılı', 'enlem', 'boylam'], ds_kw=['volkan', 'Türkiye', 'volkan haritası', 'Ağrı Dağı', 'Erciyes']),
}
