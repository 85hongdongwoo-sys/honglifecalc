"""Card illustration library: hand-drawn look scenes (800x450) built from simple shapes.
Style follows /assets/art/ic-*.svg (flat soft shapes + paper-grain filter + slight wobble).
No text, no numbers, no faces, no logos."""
import math, random

W, H = 800, 450
C = dict(
    ind="#4f46e5", ind2="#6366f1", vio="#7c3aed", vio2="#8b5cf6", lav="#a5b4fc", lav2="#c7d2fe",
    pale="#eef2ff", pale2="#e0e7ff", paper="#fbfaff", paper2="#f5f3ff", ink="#312e81", ink2="#3730a3",
    coral="#f59a8b", coral2="#ee7f73", sky="#7cc3f0", sky2="#4ea8de", gold="#f2c14e", gold2="#d9a531",
    gold3="#f7d77e", pink="#f4a6c6", lilac="#ddd6fe", white="#ffffff",
)


def filt(seed):
    return f'''<filter id="g" x="-4%" y="-4%" width="108%" height="108%" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency="0.75 0.065" numOctaves="3" seed="{seed}" result="n"/>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.9 1.25" result="m"/>
<feFlood flood-color="#1e1b4b" flood-opacity="0.09" result="f"/>
<feComposite in="f" in2="m" operator="in" result="dk"/>
<feComposite in="dk" in2="SourceAlpha" operator="in" result="dk2"/>
<feTurbulence type="fractalNoise" baseFrequency="0.42 0.04" numOctaves="2" seed="{seed+5}" result="n2"/>
<feColorMatrix in="n2" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 1.35" result="m2"/>
<feFlood flood-color="#ffffff" flood-opacity="0.22" result="f2"/>
<feComposite in="f2" in2="m2" operator="in" result="lt"/>
<feComposite in="lt" in2="SourceAlpha" operator="in" result="lt2"/>
<feMerge result="mg"><feMergeNode in="SourceGraphic"/><feMergeNode in="dk2"/><feMergeNode in="lt2"/></feMerge>
<feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="2" seed="{seed+9}" result="w"/>
<feDisplacementMap in="mg" in2="w" scale="6"/>
</filter>'''


BGS = [
    ("#eef2ff", "#e0e7ff", 135), ("#f5f3ff", "#e0e7ff", 160), ("#eef2ff", "#ede9fe", 110),
    ("#e0f2fe", "#eef2ff", 140), ("#f5f3ff", "#eef2ff", 90), ("#eef2ff", "#dbeafe", 120),
    ("#fdf2f8", "#eef2ff", 150), ("#ede9fe", "#e0e7ff", 100),
]


def background(rng, variant=None):
    a, b, ang = BGS[variant % len(BGS)] if variant is not None else rng.choice(BGS)
    r = math.radians(ang)
    x2, y2 = 0.5 + 0.5 * math.cos(r), 0.5 + 0.5 * math.sin(r)
    x1, y1 = 1 - x2, 1 - y2
    s = [f'<linearGradient id="bg" x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>']
    body = ['<rect width="800" height="450" fill="url(#bg)"/>']
    # soft blobs
    cols = [C["lav2"], C["lilac"], "#dbeafe", "#fce7f3", C["pale2"]]
    for i in range(rng.randint(2, 3)):
        cx, cy = rng.uniform(-40, 840), rng.choice([rng.uniform(-60, 80), rng.uniform(370, 500)])
        rr = rng.uniform(110, 220)
        body.append(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rr:.0f}" ry="{rr*rng.uniform(.6,.9):.0f}" fill="{rng.choice(cols)}" opacity="{rng.uniform(.45,.75):.2f}"/>')
    # sparkles / dots
    for i in range(rng.randint(4, 7)):
        x, y = rng.uniform(30, 770), rng.uniform(25, 425)
        if rng.random() < .5:
            body.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rng.uniform(3,7):.1f}" fill="{rng.choice([C["lav"],C["white"],C["lav2"]])}" opacity=".85"/>')
        else:
            body.append(sparkle(x, y, rng.uniform(7, 13), rng.choice([C["white"], C["lav"], C["gold3"]])))
    return s, body


def sparkle(x, y, r, col):
    k = r * .28
    return f'<path d="M{x:.1f} {y-r:.1f}Q{x+k:.1f} {y-k:.1f} {x+r:.1f} {y:.1f}Q{x+k:.1f} {y+k:.1f} {x:.1f} {y+r:.1f}Q{x-k:.1f} {y+k:.1f} {x-r:.1f} {y:.1f}Q{x-k:.1f} {y-k:.1f} {x:.1f} {y-r:.1f}z" fill="{col}"/>'


def shadow(x, y, rx, ry=None, op=.16):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry or rx*.18:.1f}" fill="{C["ink"]}" opacity="{op}"/>'


def place(svg, x, y, s=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{svg}</g>'


def scene(key, parts, seed=None, bg=None, ground=True, zoom=1.12, under=()):
    seed = seed if seed is not None else (sum(map(ord, key)) * 7) % 997
    rng = random.Random(seed)
    defs, body = background(rng, bg)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450">', '<defs>', *defs, filt(seed % 90 + 3), '</defs>', *body, *under]
    out.append(f'<g transform="translate(400 250) scale({zoom}) translate(-400 -250)">')
    if ground:
        out.append(f'<ellipse cx="400" cy="408" rx="330" ry="34" fill="{C["lav2"]}" opacity=".55"/>')
    out.append('<g filter="url(#g)">')
    out.extend(parts)
    out.append('</g></g></svg>')
    return "\n".join(out)

# ---------------------------------------------------------------- objects
# each draws around origin (0,0), roughly within +-100 units


def coin(r=40, face=None):
    face = face or C["gold"]
    return (f'<circle r="{r}" fill="{C["gold2"]}" cy="{r*.12:.1f}"/><circle r="{r}" fill="{face}"/>'
            f'<circle r="{r*.68:.1f}" fill="none" stroke="{C["gold2"]}" stroke-width="{r*.1:.1f}"/>'
            + sparkle(0, 0, r * .36, C["gold2"]) +
            f'<path d="M{-r*.62:.1f} {-r*.35:.1f}a{r*.72:.1f} {r*.72:.1f} 0 0 1 {r*.45:.1f} {-r*.33:.1f}" stroke="#fff" stroke-opacity=".6" stroke-width="{r*.08:.1f}" fill="none" stroke-linecap="round"/>')


def coin_stack(n=4, rx=46, ry=14, step=16):
    s = []
    for i in range(n):
        y = -i * step
        s.append(f'<rect x="{-rx}" y="{y-step:.0f}" width="{2*rx}" height="{step}" fill="{C["gold2"]}"/>'
                 f'<ellipse cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="{C["gold2"]}"/>'
                 f'<ellipse cy="{y-step:.0f}" rx="{rx}" ry="{ry}" fill="{C["gold"] if i%2==0 else C["gold3"]}"/>')
    top = -n * step
    s.append(f'<ellipse cy="{top}" rx="{rx*.62:.0f}" ry="{ry*.6:.0f}" fill="none" stroke="{C["gold2"]}" stroke-width="3"/>')
    return "".join(s)


def banknote(w=150, h=80, col=None):
    col = col or C["lav"]
    return (f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="9" fill="{col}"/>'
            f'<rect x="{-w/2+9}" y="{-h/2+9}" width="{w-18}" height="{h-18}" rx="6" fill="none" stroke="{C["paper"]}" stroke-width="3" opacity=".8"/>'
            f'<circle r="{h*.24:.0f}" fill="{C["paper"]}" opacity=".9"/><circle r="{h*.12:.0f}" fill="{col}"/>'
            f'<circle cx="{-w*.33:.0f}" r="6" fill="{C["paper"]}" opacity=".8"/><circle cx="{w*.33:.0f}" r="6" fill="{C["paper"]}" opacity=".8"/>')


def calendar(w=170, h=170, mark=(2, 3), band=None, marks2=()):
    band = band or C["ind2"]
    s = [f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="14" fill="{C["paper"]}"/>',
         f'<path d="M{-w/2} {-h/2+14}a14 14 0 0 1 14 -14h{w-28}a14 14 0 0 1 14 14v{h*.2:.0f}h{-w}z" fill="{band}"/>',
         f'<rect x="{-w*.28:.0f}" y="{-h/2-14}" width="12" height="30" rx="6" fill="{C["ink"]}"/>',
         f'<rect x="{w*.28-12:.0f}" y="{-h/2-14}" width="12" height="30" rx="6" fill="{C["ink"]}"/>']
    gx0, gy0 = -w / 2 + w * .1, -h / 2 + h * .2 + h * .1
    cw, ch = w * .8 / 4, h * .62 / 4
    for r in range(4):
        for c in range(4):
            fill = C["lav2"]
            if (r, c) == mark: fill = C["coral"]
            elif (r, c) in marks2: fill = C["vio2"]
            s.append(f'<rect x="{gx0+c*cw+3:.1f}" y="{gy0+r*ch+3:.1f}" width="{cw-6:.1f}" height="{ch-6:.1f}" rx="4" fill="{fill}"/>')
    return "".join(s)


def envelope(w=150, h=100, col=None, open_=False):
    col = col or C["paper"]
    s = f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="10" fill="{col}"/>'
    if open_:
        s = f'<path d="M{-w/2} {-h/2+4}L0 {-h/2-h*.55:.0f}L{w/2} {-h/2+4}z" fill="{C["lav2"]}"/>' + s
    s += f'<path d="M{-w/2+6} {-h/2+8}L0 {h*.1:.0f}L{w/2-6} {-h/2+8}" fill="none" stroke="{C["lav"]}" stroke-width="5" stroke-linejoin="round"/>'
    return s


def clock(r=70, rim=None, hands=(-60, 60), face=None):
    rim = rim or C["ind2"]
    face = face or C["paper"]
    a1, a2 = [math.radians(a - 90) for a in hands]
    s = [f'<circle r="{r}" fill="{rim}"/><circle r="{r*.82:.0f}" fill="{face}"/>']
    for i in range(12):
        a = math.radians(i * 30)
        rr = r * .7
        s.append(f'<circle cx="{rr*math.cos(a):.1f}" cy="{rr*math.sin(a):.1f}" r="{r*.045 if i%3 else r*.07:.1f}" fill="{C["lav"]}"/>')
    s.append(f'<path d="M0 0L{r*.38*math.cos(a1):.1f} {r*.38*math.sin(a1):.1f}" stroke="{C["ink"]}" stroke-width="{r*.09:.1f}" stroke-linecap="round"/>')
    s.append(f'<path d="M0 0L{r*.58*math.cos(a2):.1f} {r*.58*math.sin(a2):.1f}" stroke="{C["coral2"]}" stroke-width="{r*.06:.1f}" stroke-linecap="round"/>')
    s.append(f'<circle r="{r*.08:.1f}" fill="{C["ink"]}"/>')
    return "".join(s)


def alarm_clock(r=60):
    return (f'<path d="M{-r*.6:.0f} {r*.7:.0f}l-14 22M{r*.6:.0f} {r*.7:.0f}l14 22" stroke="{C["ink"]}" stroke-width="9" stroke-linecap="round"/>'
            f'<circle cx="{-r*.7:.0f}" cy="{-r*.78:.0f}" r="{r*.32:.0f}" fill="{C["coral"]}"/><circle cx="{r*.7:.0f}" cy="{-r*.78:.0f}" r="{r*.32:.0f}" fill="{C["coral"]}"/>'
            + clock(r, rim=C["vio"], hands=(-30, 90)))


def stopwatch(r=80):
    return (f'<rect x="-14" y="{-r-30}" width="28" height="22" rx="5" fill="{C["ink"]}"/><rect x="-24" y="{-r-38}" width="48" height="12" rx="6" fill="{C["coral"]}"/>'
            f'<rect x="{r*.62:.0f}" y="{-r*.9:.0f}" width="20" height="14" rx="4" fill="{C["ind"]}" transform="rotate(40)"/>'
            + clock(r, rim=C["ind"], hands=(0, 110)) +
            f'<path d="M0 0L0 {-r*.82:.0f}A{r*.82:.0f} {r*.82:.0f} 0 0 1 {r*.82*math.sin(math.radians(110)):.1f} {-r*.82*math.cos(math.radians(110)):.1f}z" fill="{C["lav2"]}" opacity=".55"/>')


def hourglass(h=150, col=None):
    col = col or C["ind2"]
    w = h * .55
    return (f'<rect x="{-w/2-8:.0f}" y="{-h/2}" width="{w+16:.0f}" height="16" rx="6" fill="{col}"/>'
            f'<rect x="{-w/2-8:.0f}" y="{h/2-16}" width="{w+16:.0f}" height="16" rx="6" fill="{col}"/>'
            f'<path d="M{-w/2+4:.0f} {-h/2+16}h{w-8:.0f}c0 {h*.22:.0f} -{w*.32:.0f} {h*.26:.0f} -{w*.34:.0f} {h*.34-16:.0f}c{w*.02:.0f} {h*.08:.0f} {w*.34:.0f} {h*.12:.0f} {w*.34:.0f} {h*.34:.0f}h{-w+8:.0f}c0 -{h*.22:.0f} {w*.32:.0f} -{h*.26:.0f} {w*.34:.0f} -{h*.34:.0f}c-{w*.02:.0f} -{h*.08:.0f} -{w*.34:.0f} -{h*.12:.0f} -{w*.34:.0f} -{h*.34-16:.0f}z" fill="#ffffff" stroke="{C["lav"]}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{-w*.3:.0f} {-h*.22:.0f}h{w*.6:.0f}l-{w*.3:.0f} {h*.2:.0f}z" fill="{C["gold"]}"/>'
            f'<path d="M0 {h*.05:.0f}v{h*.2:.0f}" stroke="{C["gold"]}" stroke-width="3"/>'
            f'<path d="M{-w*.36:.0f} {h/2-17}q{w*.36:.0f} -{h*.22:.0f} {w*.72:.0f} 0z" fill="{C["gold"]}"/>')


def briefcase(w=170, h=120, col=None):
    col = col or C["ind"]
    return (f'<path d="M{-w*.18:.0f} {-h/2}v-18a10 10 0 0 1 10 -10h{w*.36-20:.0f}a10 10 0 0 1 10 10v18" fill="none" stroke="{C["ink"]}" stroke-width="10"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="14" fill="{col}"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h*.42:.0f}" rx="14" fill="{C["ind2"]}"/>'
            f'<rect x="-14" y="{-h*.12:.0f}" width="28" height="22" rx="4" fill="{C["gold"]}"/>')


def moon(r=60, col=None):
    col = col or C["gold3"]
    return (f'<path d="M{r*.2:.0f} {-r}A{r} {r} 0 1 0 {r} {r*.25:.0f}A{r*.8:.0f} {r*.8:.0f} 0 0 1 {r*.2:.0f} {-r}z" fill="{col}"/>'
            f'<circle cx="{-r*.35:.0f}" cy="{r*.1:.0f}" r="{r*.12:.0f}" fill="{C["gold"]}" opacity=".6"/><circle cx="{-r*.05:.0f}" cy="{r*.5:.0f}" r="{r*.08:.0f}" fill="{C["gold"]}" opacity=".6"/>')


def star(r=20, col=None, pts=5):
    col = col or C["gold"]
    d = []
    for i in range(pts * 2):
        a = math.radians(-90 + i * 180 / pts)
        rr = r if i % 2 == 0 else r * .48
        d.append(f'{rr*math.cos(a):.1f} {rr*math.sin(a):.1f}')
    return f'<path d="M{"L".join(d)}z" fill="{col}" stroke="{col}" stroke-width="{r*.15:.1f}" stroke-linejoin="round"/>'


def house(w=180, col=None, roof=None, door=None):
    col = col or C["paper"]; roof = roof or C["vio"]; door = door or C["ind2"]
    h = w * .62
    return (f'<rect x="{w*.18:.0f}" y="{-h-w*.28:.0f}" width="{w*.12:.0f}" height="{w*.3:.0f}" fill="{C["ink2"]}"/>'
            f'<rect x="{-w*.42:.0f}" y="{-h:.0f}" width="{w*.84:.0f}" height="{h:.0f}" rx="6" fill="{col}"/>'
            f'<path d="M{-w*.56:.0f} {-h+8:.0f}L0 {-h-w*.42:.0f}L{w*.56:.0f} {-h+8:.0f}z" fill="{roof}" stroke="{roof}" stroke-width="10" stroke-linejoin="round"/>'
            f'<rect x="{-w*.1:.0f}" y="{-h*.55:.0f}" width="{w*.2:.0f}" height="{h*.55:.0f}" rx="6" fill="{door}"/>'
            f'<rect x="{-w*.34:.0f}" y="{-h*.7:.0f}" width="{w*.17:.0f}" height="{w*.15:.0f}" rx="4" fill="{C["sky"]}"/>'
            f'<rect x="{w*.17:.0f}" y="{-h*.7:.0f}" width="{w*.17:.0f}" height="{w*.15:.0f}" rx="4" fill="{C["sky"]}"/>')


def car(w=230, col=None):
    col = col or C["ind2"]
    return (f'<path d="M{-w*.3:.0f} -36c14 -40 34 -52 {w*.3:.0f} -52s{w*.2:.0f} 12 {w*.3:.0f} 52z" fill="{col}"/>'
            f'<path d="M{-w*.22:.0f} -38c10 -28 24 -36 {w*.2:.0f} -36v36z" fill="{C["sky"]}" opacity=".9"/>'
            f'<path d="M{w*.03:.0f} -74c{w*.1:.0f} 0 {w*.16:.0f} 10 {w*.2:.0f} 36h-{w*.2:.0f}z" fill="{C["sky"]}" opacity=".9"/>'
            f'<rect x="{-w/2}" y="-40" width="{w}" height="50" rx="22" fill="{col}"/>'
            f'<rect x="{w/2-22:.0f}" y="-28" width="16" height="10" rx="4" fill="{C["gold3"]}"/>'
            f'<rect x="{-w/2+6:.0f}" y="-26" width="12" height="9" rx="3" fill="{C["coral"]}"/>'
            f'<circle cx="{-w*.28:.0f}" cy="12" r="28" fill="{C["ink"]}"/><circle cx="{w*.28:.0f}" cy="12" r="28" fill="{C["ink"]}"/>'
            f'<circle cx="{-w*.28:.0f}" cy="12" r="11" fill="{C["lav2"]}"/><circle cx="{w*.28:.0f}" cy="12" r="11" fill="{C["lav2"]}"/>')


def fuel_pump(h=190):
    return (f'<rect x="-50" y="{-h}" width="100" height="{h}" rx="14" fill="{C["vio"]}"/>'
            f'<rect x="-34" y="{-h+20}" width="68" height="52" rx="8" fill="{C["paper"]}"/>'
            f'<rect x="-24" y="{-h+34}" width="40" height="8" rx="4" fill="{C["lav"]}"/><rect x="-24" y="{-h+50}" width="26" height="8" rx="4" fill="{C["lav"]}"/>'
            f'<rect x="-60" y="-14" width="120" height="16" rx="6" fill="{C["ink"]}"/>'
            f'<path d="M50 {-h+70}h22a12 12 0 0 1 12 12v70a10 10 0 0 1 -20 0v-40" fill="none" stroke="{C["ink"]}" stroke-width="9" stroke-linecap="round"/>'
            f'<rect x="54" y="{-h+60}" width="22" height="34" rx="6" fill="{C["ink2"]}"/>'
            f'<path d="M0 {-h*.42:.0f}c-14 18 -18 26 -18 36a18 18 0 0 0 36 0c0 -10 -4 -18 -18 -36z" fill="{C["sky"]}"/>')


def droplet(r=30, col=None):
    col = col or C["sky"]
    return f'<path d="M0 {-r*1.6:.0f}C{r*.5:.0f} {-r*.8:.0f} {r} {-r*.3:.0f} {r} {r*.2:.0f}a{r} {r} 0 0 1 {-2*r} 0c0 -{r*.5:.0f} {r*.5:.0f} -{r:.0f} {r} -{r*1.8:.0f}z" fill="{col}"/><ellipse cx="{-r*.4:.0f}" cy="{r*.1:.0f}" rx="{r*.15:.0f}" ry="{r*.3:.0f}" fill="#fff" opacity=".6"/>'


def plane(s=1, col=None):
    col = col or C["paper"]
    return (f'<path d="M-110 6c0 -12 10 -16 30 -16h150c22 0 40 8 40 16s-18 16 -40 16h-150c-20 0 -30 -4 -30 -16z" fill="{col}"/>'
            f'<path d="M-10 -8l-40 -70h26l60 70z" fill="{C["ind2"]}"/><path d="M-10 18l-40 64h26l60 -64z" fill="{C["ind"]}"/>'
            f'<path d="M-104 0l-16 -40h18l26 34z" fill="{C["vio"]}"/>'
            f'<circle cx="60" cy="2" r="6" fill="{C["sky"]}"/><circle cx="40" cy="2" r="6" fill="{C["sky"]}"/><circle cx="20" cy="2" r="6" fill="{C["sky"]}"/>')


def suitcase(w=130, h=160, col=None):
    col = col or C["coral"]
    return (f'<path d="M-26 {-h/2}v-26a8 8 0 0 1 8 -8h36a8 8 0 0 1 8 8v26" fill="none" stroke="{C["ink"]}" stroke-width="9"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="18" fill="{col}"/>'
            f'<path d="M{-w*.22:.0f} {-h/2+10}v{h-20}M{w*.22:.0f} {-h/2+10}v{h-20}" stroke="{C["coral2"]}" stroke-width="10" stroke-linecap="round"/>'
            f'<circle cx="{-w*.28:.0f}" cy="{h/2+8}" r="9" fill="{C["ink"]}"/><circle cx="{w*.28:.0f}" cy="{h/2+8}" r="9" fill="{C["ink"]}"/>'
            f'<rect x="{-w*.08:.0f}" y="{-h*.2:.0f}" width="{w*.3:.0f}" height="{h*.2:.0f}" rx="5" fill="{C["paper"]}" transform="rotate(-8)"/>')


def piggy(w=200, col=None):
    col = col or C["pink"]
    dark = "#e88fb3"
    return (f'<rect x="-60" y="40" width="26" height="44" rx="8" fill="{dark}"/><rect x="36" y="40" width="26" height="44" rx="8" fill="{dark}"/>'
            f'<ellipse rx="{w/2}" ry="{w*.37:.0f}" fill="{col}"/>'
            f'<rect x="-46" y="40" width="26" height="40" rx="8" fill="{col}"/><rect x="50" y="40" width="26" height="40" rx="8" fill="{col}"/>'
            f'<path d="M30 -64l18 -30 16 38z" fill="{dark}"/>'
            f'<ellipse cx="{w/2+6:.0f}" cy="6" rx="22" ry="26" fill="{dark}"/><circle cx="{w/2+2:.0f}" cy="0" r="4" fill="{C["ink"]}"/><circle cx="{w/2+12:.0f}" cy="12" r="4" fill="{C["ink"]}"/>'
            f'<path d="M{-w/2:.0f} 0c-22 -6 -26 -26 -10 -30" fill="none" stroke="{dark}" stroke-width="7" stroke-linecap="round"/>'
            f'<rect x="-34" y="-74" width="56" height="10" rx="5" fill="{C["ink"]}"/>'
            f'<circle cx="62" cy="-22" r="6" fill="{C["ink"]}"/>')


def chart_card(w=220, h=160, kind="line", trend="up", col=None):
    col = col or C["ind2"]
    s = [f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="16" fill="{C["paper"]}"/>']
    for i in range(1, 4):
        y = -h / 2 + i * h / 4
        s.append(f'<path d="M{-w/2+18} {y:.0f}h{w-36}" stroke="{C["pale2"]}" stroke-width="3"/>')
    if kind == "line":
        pts = [(-.4, .3), (-.2, .1), (0, .18), (.2, -.12), (.4, -.32)] if trend == "up" else [(-.4, -.3), (-.2, -.1), (0, -.16), (.2, .12), (.4, .3)]
        d = "M" + "L".join(f"{x*w:.0f} {y*h:.0f}" for x, y in pts)
        s.append(f'<path d="{d}L{.4*w:.0f} {h/2-12:.0f}L{-.4*w:.0f} {h/2-12:.0f}z" fill="{C["lav2"]}" opacity=".7"/>')
        s.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
        s.append(f'<circle cx="{pts[-1][0]*w:.0f}" cy="{pts[-1][1]*h:.0f}" r="11" fill="{C["coral"]}"/>')
    elif kind == "bars":
        hs = [.25, .4, .35, .55, .72] if trend == "up" else [.72, .58, .45, .32, .2]
        bw = w * .8 / 5
        for i, hh in enumerate(hs):
            x = -w * .4 + i * bw + 6
            s.append(f'<rect x="{x:.0f}" y="{h/2-14-hh*h:.0f}" width="{bw-12:.0f}" height="{hh*h:.0f}" rx="6" fill="{[C["lav"],C["ind2"],C["vio2"],C["ind"],C["coral"]][i] if trend=="up" else [C["ind"],C["ind2"],C["vio2"],C["lav"],C["sky"]][i]}"/>')
    return "".join(s)


def doc(w=150, h=190, lines=5, col=None, accent=None, check=False):
    col = col or C["paper"]; accent = accent or C["lav"]
    s = [f'<path d="M{-w/2} {-h/2+10}a10 10 0 0 1 10 -10h{w-40}l30 30v{h-30}a10 10 0 0 1 -10 10h{-w+20}a10 10 0 0 1 -10 -10z" fill="{col}"/>',
         f'<path d="M{w/2-30} {-h/2}v24a6 6 0 0 0 6 6h24z" fill="{C["lav2"]}"/>']
    for i in range(lines):
        y = -h / 2 + 46 + i * (h - 70) / max(lines, 1)
        ln = w * (.62 if i % 3 == 2 else .74)
        s.append(f'<rect x="{-w/2+20}" y="{y:.0f}" width="{ln:.0f}" height="9" rx="4.5" fill="{accent}"/>')
    if check:
        s.append(f'<circle cx="{w/2-12}" cy="{h/2-12}" r="26" fill="{C["ind"]}"/><path d="M{w/2-24} {h/2-12}l9 9 16 -18" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(s)


def receipt(w=130, h=190, col=None):
    col = col or C["paper"]
    zig = "".join(f"l{w/8:.1f} 12l{w/8:.1f} -12" for _ in range(4))
    s = [f'<path d="M{-w/2} {-h/2}h{w}v{h}{zig.replace("l","L") if False else ""}" fill="none"/>',
         f'<path d="M{-w/2} {-h/2}h{w}v{h-6}' + "".join(f"l{-w/8:.1f} 12l{-w/8:.1f} -12" for _ in range(4)) + 'z" fill="' + col + '"/>']
    for i in range(5):
        y = -h / 2 + 28 + i * 26
        s.append(f'<rect x="{-w/2+18}" y="{y}" width="{w*.42:.0f}" height="8" rx="4" fill="{C["lav"]}"/><rect x="{w/2-18-w*.18:.0f}" y="{y}" width="{w*.18:.0f}" height="8" rx="4" fill="{C["ind2"] if i==4 else C["lav2"]}"/>')
    s.append(f'<path d="M{-w/2+16} {-h/2+28+4*26-12}h{w-32}" stroke="{C["lav2"]}" stroke-width="3" stroke-dasharray="6 6"/>')
    return "".join(s)


def answer_card(w=170, h=200, filled_seed=3, col=None):
    col = col or C["paper"]
    rng = random.Random(filled_seed)
    s = [f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="12" fill="{col}"/>',
         f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="26" rx="12" fill="{C["vio"]}"/><rect x="{-w/2}" y="{-h/2+14}" width="{w}" height="12" fill="{C["vio"]}"/>']
    rows, cols = 7, 5
    for r in range(rows):
        pick = rng.randrange(cols)
        for c in range(cols):
            x = -w / 2 + 26 + c * (w - 52) / (cols - 1)
            y = -h / 2 + 48 + r * (h - 66) / (rows - 1)
            if c == pick:
                s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="{C["ind"]}"/>')
            else:
                s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="none" stroke="{C["lav"]}" stroke-width="3"/>')
    return "".join(s)


def exam_sheet(w=160, h=210, col=None, figure=None):
    col = col or C["paper"]
    s = [f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="10" fill="{col}"/>',
         f'<rect x="{-w/2+16}" y="{-h/2+16}" width="{w*.5:.0f}" height="12" rx="6" fill="{C["ind2"]}"/>']
    y = -h / 2 + 46
    for i in range(3):
        s.append(f'<circle cx="{-w/2+22}" cy="{y+4}" r="7" fill="{C["lav"]}"/><rect x="{-w/2+36}" y="{y}" width="{w*.62:.0f}" height="8" rx="4" fill="{C["lav2"]}"/>'
                 f'<rect x="{-w/2+36}" y="{y+16}" width="{w*.45:.0f}" height="8" rx="4" fill="{C["lav2"]}"/>')
        y += 44
    if figure == "graph":
        s.append(f'<rect x="{-w/2+20}" y="{y-8}" width="{w-40}" height="{h/2-y:.0f}" rx="6" fill="{C["pale2"]}"/><path d="M{-w/2+30} {h/2-16}q{w*.3:.0f} -60 {w-60} -40" stroke="{C["vio"]}" stroke-width="5" fill="none"/>')
    return "".join(s)


def pencil(l=200, col=None):
    col = col or C["gold"]
    return (f'<rect x="{-l/2}" y="-13" width="{l*.78:.0f}" height="26" rx="4" fill="{col}"/>'
            f'<rect x="{-l/2}" y="-13" width="{l*.78:.0f}" height="9" fill="{C["gold2"]}" opacity=".6"/>'
            f'<rect x="{-l/2-22}" y="-13" width="24" height="26" rx="6" fill="{C["pink"]}"/><rect x="{-l/2-2}" y="-13" width="10" height="26" fill="{C["lav"]}"/>'
            f'<path d="M{l*.28:.0f} -13L{l/2:.0f} 0L{l*.28:.0f} 13z" fill="#fde7c8"/><path d="M{l*.44:.0f} -4L{l/2:.0f} 0L{l*.44:.0f} 4z" fill="{C["ink"]}"/>')


def calculator(w=140, h=190):
    s = [f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="18" fill="{C["ind"]}"/>',
         f'<rect x="{-w/2+16}" y="{-h/2+16}" width="{w-32}" height="44" rx="8" fill="{C["pale"]}"/>',
         f'<rect x="{w/2-70}" y="{-h/2+32}" width="44" height="10" rx="5" fill="{C["lav"]}"/>']
    bw = (w - 32 - 18) / 4
    for r in range(3):
        for c in range(4):
            x = -w / 2 + 16 + c * (bw + 6)
            y = -h / 2 + 76 + r * (bw + 8)
            f = C["coral"] if c == 3 else C["lav2"]
            s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw:.0f}" height="{bw:.0f}" rx="6" fill="{f}"/>')
    return "".join(s)


def tag(w=140, h=90, col=None):
    col = col or C["coral"]
    return (f'<path d="M{-w/2} {-h/2+10}a10 10 0 0 1 10 -10h{w-40}l{30} {h/2}l-30 {h/2}h{-w+40}a10 10 0 0 1 -10 -10z" fill="{col}"/>'
            f'<circle cx="{w/2-40}" cy="0" r="9" fill="{C["paper"]}"/>'
            f'<rect x="{-w/2+18}" y="-16" width="{w*.4:.0f}" height="10" rx="5" fill="{C["paper"]}" opacity=".85"/><rect x="{-w/2+18}" y="6" width="{w*.28:.0f}" height="10" rx="5" fill="{C["paper"]}" opacity=".85"/>'
            f'<path d="M{w/2-40} 0c30 -10 40 -40 30 -60" fill="none" stroke="{C["ink"]}" stroke-width="4"/>')


def heart(r=50, col=None):
    col = col or C["coral"]
    return f'<path d="M0 {r*.9:.0f}C{-r*1.4:.0f} {-r*.05:.0f} {-r*.9:.0f} {-r*1.05:.0f} 0 {-r*.4:.0f}C{r*.9:.0f} {-r*1.05:.0f} {r*1.4:.0f} {-r*.05:.0f} 0 {r*.9:.0f}z" fill="{col}"/><ellipse cx="{-r*.45:.0f}" cy="{-r*.35:.0f}" rx="{r*.15:.0f}" ry="{r*.22:.0f}" fill="#fff" opacity=".5" transform="rotate(-30 {-r*.45:.0f} {-r*.35:.0f})"/>'


def globe(r=80):
    return (f'<circle r="{r}" fill="{C["sky"]}"/>'
            f'<path d="M{-r*.6:.0f} {-r*.5:.0f}c20 -10 40 0 36 20s-30 14 -26 40c4 20 -20 20 -30 6c-10 -20 -2 -50 20 -66z" fill="{C["lav"]}"/>'
            f'<path d="M{r*.15:.0f} {-r*.75:.0f}c26 0 50 20 46 40c-6 20 -30 10 -36 30c-6 20 10 40 -6 50c-20 6 -26 -30 -20 -50c4 -20 -20 -30 -10 -50z" fill="{C["lav"]}"/>'
            f'<ellipse rx="{r}" ry="{r*.35:.0f}" fill="none" stroke="{C["paper"]}" stroke-width="3" opacity=".7"/><ellipse rx="{r*.4:.0f}" ry="{r}" fill="none" stroke="{C["paper"]}" stroke-width="3" opacity=".7"/>')


def pin(h=110, col=None):
    col = col or C["coral2"]
    r = h * .36
    return f'<path d="M0 0C{-r*.4:.0f} {-h*.3:.0f} {-r} {-h*.5:.0f} {-r} {-h+r:.0f}a{r:.0f} {r:.0f} 0 0 1 {2*r:.0f} 0c0 {h*.15:.0f} {-r*.6:.0f} {h*.35:.0f} {-r} {h-r:.0f}z" fill="{col}"/><circle cy="{-h+r:.0f}" r="{r*.42:.0f}" fill="{C["paper"]}"/>'


def phone(w=120, h=220, screen=None):
    s = (f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="20" fill="{C["ink"]}"/>'
         f'<rect x="{-w/2+9}" y="{-h/2+16}" width="{w-18}" height="{h-32}" rx="10" fill="{C["paper"]}"/>'
         f'<rect x="-16" y="{-h/2+6}" width="32" height="5" rx="2.5" fill="{C["ind2"]}"/>')
    return s + (screen or "")


def qr(size=80, seed=5):
    rng = random.Random(seed)
    n = 9
    c = size / n
    s = [f'<rect x="{-size/2-6:.0f}" y="{-size/2-6:.0f}" width="{size+12:.0f}" height="{size+12:.0f}" rx="6" fill="#fff"/>']
    finders = [(0, 0), (0, n - 3), (n - 3, 0)]
    for (fr, fc) in finders:
        x, y = -size / 2 + fc * c, -size / 2 + fr * c
        s.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{3*c:.1f}" height="{3*c:.1f}" rx="3" fill="{C["ink"]}"/><rect x="{x+c*.7:.1f}" y="{y+c*.7:.1f}" width="{c*1.6:.1f}" height="{c*1.6:.1f}" fill="#fff"/><rect x="{x+c:.1f}" y="{y+c:.1f}" width="{c:.1f}" height="{c:.1f}" fill="{C["ind"]}"/>')
    for r in range(n):
        for cc in range(n):
            if any(fr <= r < fr + 3 and fc <= cc < fc + 3 for fr, fc in finders):
                continue
            if rng.random() < .5:
                s.append(f'<rect x="{-size/2+cc*c:.1f}" y="{-size/2+r*c:.1f}" width="{c:.1f}" height="{c:.1f}" fill="{C["ink"]}"/>')
    return "".join(s)


def gift(w=120, col=None, rib=None):
    col = col or C["vio2"]; rib = rib or C["gold"]
    return (f'<rect x="{-w/2}" y="{-w*.55:.0f}" width="{w}" height="{w*.85:.0f}" rx="10" fill="{col}"/>'
            f'<rect x="{-w/2-8}" y="{-w*.65:.0f}" width="{w+16}" height="{w*.25:.0f}" rx="8" fill="{C["vio"]}"/>'
            f'<rect x="-10" y="{-w*.65:.0f}" width="20" height="{w*.95:.0f}" fill="{rib}"/>'
            f'<path d="M0 {-w*.65:.0f}c-20 -30 -46 -20 -34 -4s34 4 34 4c0 0 22 12 34 -4s-14 -26 -34 4z" fill="{rib}"/>')


def xmas_tree(h=220):
    w = h * .7
    s = [f'<rect x="-14" y="{-h*.12:.0f}" width="28" height="{h*.14:.0f}" rx="4" fill="{C["ink2"]}"/>']
    for i, (yy, ww) in enumerate([(-.18, 1), (-.45, .78), (-.7, .55)]):
        s.append(f'<path d="M{-w/2*ww:.0f} {yy*h:.0f}L0 {(yy-.36)*h:.0f}L{w/2*ww:.0f} {yy*h:.0f}z" fill="{[C["ind"],C["ind2"],C["vio2"]][i]}" stroke="{[C["ind"],C["ind2"],C["vio2"]][i]}" stroke-width="14" stroke-linejoin="round"/>')
    for (x, y, col) in [(-.18, -.25, C["coral"]), (.2, -.3, C["gold"]), (0, -.5, C["sky"]), (-.12, -.62, C["gold"]), (.14, -.75, C["coral"]), (.08, -.42, C["pink"]), (-.25, -.45, C["gold3"])]:
        s.append(f'<circle cx="{x*w:.0f}" cy="{y*h:.0f}" r="{h*.035:.0f}" fill="{col}"/>')
    s.append(f'<g transform="translate(0 {-h*1.08:.0f})">{star(h*.1, C["gold"])}</g>')
    return "".join(s)


def wallet(w=170, h=120, col=None):
    col = col or C["vio"]
    return (f'<rect x="{-w/2+10}" y="{-h/2-26}" width="{w*.6:.0f}" height="50" rx="6" fill="{C["lav"]}" transform="rotate(-8)"/>'
            f'<rect x="{-w/2+24}" y="{-h/2-20}" width="{w*.6:.0f}" height="46" rx="6" fill="{C["lav2"]}" transform="rotate(4)"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="18" fill="{col}"/>'
            f'<rect x="{w/2-56}" y="-20" width="64" height="44" rx="14" fill="{C["vio2"]}"/><circle cx="{w/2-30}" cy="2" r="8" fill="{C["gold"]}"/>')


def credit_card(w=170, h=108, col=None):
    col = col or C["ind"]
    return (f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="12" fill="{col}"/>'
            f'<rect x="{-w/2}" y="{-h/2+20}" width="{w}" height="18" fill="{C["ink"]}"/>'
            f'<rect x="{-w/2+16}" y="{h/2-44}" width="30" height="22" rx="4" fill="{C["gold"]}"/>'
            f'<rect x="{-w/2+56}" y="{h/2-36}" width="{w*.4:.0f}" height="8" rx="4" fill="{C["lav"]}"/>')


def hard_hat(w=170, col=None):
    col = col or C["gold"]
    return (f'<path d="M{-w*.4:.0f} 0a{w*.4:.0f} {w*.38:.0f} 0 0 1 {w*.8:.0f} 0z" fill="{col}"/>'
            f'<path d="M-12 {-w*.37:.0f}h24v{w*.3:.0f}h-24z" fill="{C["gold2"]}"/>'
            f'<rect x="{-w/2}" y="-6" width="{w}" height="22" rx="10" fill="{C["gold2"]}"/>')


def warning(s=150, col=None):
    col = col or C["coral"]
    h = s * .87
    return (f'<path d="M0 {-h*.62:.0f}L{s/2:.0f} {h*.38:.0f}H{-s/2:.0f}z" fill="{col}" stroke="{col}" stroke-width="22" stroke-linejoin="round"/>'
            f'<path d="M0 {-h*.62+28:.0f}L{s/2-26:.0f} {h*.38-12:.0f}H{-s/2+26:.0f}z" fill="{C["paper"]}" stroke="{C["paper"]}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M6 {-h*.25:.0f}l-22 {h*.3:.0f}h16l-8 {h*.26:.0f}l26 -{h*.34:.0f}h-16l10 -{h*.22:.0f}z" fill="{C["ind"]}"/>')


def bolt(h=120, col=None):
    col = col or C["gold"]
    return f'<path d="M{h*.12:.0f} {-h/2}L{-h*.3:.0f} {h*.08:.0f}h{h*.28:.0f}L{-h*.12:.0f} {h/2}L{h*.32:.0f} {-h*.1:.0f}h{-h*.28:.0f}z" fill="{col}" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'


def flame(h=110, col=None):
    col = col or C["coral"]
    return f'<path d="M0 {h*.5:.0f}c-{h*.35:.0f} 0 -{h*.45:.0f} -{h*.3:.0f} -{h*.35:.0f} -{h*.55:.0f}c{h*.08:.0f} -{h*.2:.0f} {h*.2:.0f} -{h*.25:.0f} {h*.18:.0f} -{h*.45:.0f}c{h*.2:.0f} {h*.1:.0f} {h*.18:.0f} {h*.25:.0f} {h*.15:.0f} {h*.3:.0f}c{h*.1:.0f} -{h*.05:.0f} {h*.12:.0f} -{h*.12:.0f} {h*.1:.0f} -{h*.2:.0f}c{h*.2:.0f} {h*.2:.0f} {h*.25:.0f} {h*.45:.0f} {h*.2:.0f} {h*.6:.0f}c-{h*.05:.0f} {h*.2:.0f} -{h*.15:.0f} {h*.3:.0f} -{h*.28:.0f} {h*.3:.0f}z" fill="{col}"/><path d="M0 {h*.45:.0f}c-{h*.15:.0f} 0 -{h*.2:.0f} -{h*.15:.0f} -{h*.12:.0f} -{h*.28:.0f}c{h*.05:.0f} -{h*.08:.0f} {h*.1:.0f} -{h*.12:.0f} {h*.1:.0f} -{h*.22:.0f}c{h*.12:.0f} {h*.08:.0f} {h*.2:.0f} {h*.22:.0f} {h*.14:.0f} {h*.36:.0f}c-{h*.03:.0f} {h*.08:.0f} -{h*.07:.0f} {h*.14:.0f} -{h*.12:.0f} {h*.14:.0f}z" fill="{C["gold3"]}"/>'


def flask(h=170, liquid=None):
    liquid = liquid or C["vio2"]
    w = h * .7
    return (f'<path d="M{-h*.12:.0f} {-h/2}v{h*.32:.0f}L{-w/2:.0f} {h*.4:.0f}a12 12 0 0 0 10 {h*.1:.0f}h{w-20:.0f}a12 12 0 0 0 10 -{h*.1:.0f}L{h*.12:.0f} {-h*.18:.0f}v-{h*.32:.0f}z" fill="{C["paper"]}" opacity=".95"/>'
            f'<path d="M{-w*.33:.0f} {h*.12:.0f}h{w*.66:.0f}L{w/2-4:.0f} {h*.4:.0f}a10 10 0 0 1 -8 {h*.08:.0f}h-{w-16:.0f}a10 10 0 0 1 -8 -{h*.08:.0f}z" fill="{liquid}"/>'
            f'<rect x="{-h*.18:.0f}" y="{-h/2-10:.0f}" width="{h*.36:.0f}" height="16" rx="6" fill="{C["ind"]}"/>'
            f'<circle cx="-12" cy="{h*.28:.0f}" r="7" fill="#fff" opacity=".6"/><circle cx="14" cy="{h*.2:.0f}" r="5" fill="#fff" opacity=".6"/><circle cx="4" cy="{h*.02:.0f}" r="6" fill="{C["lav"]}"/><circle cx="-6" cy="{-h*.14:.0f}" r="4" fill="{C["lav"]}"/>')


def grad_cap(w=200, col=None):
    col = col or C["ind"]
    return (f'<path d="M{-w*.3:.0f} 6v40c{w*.15:.0f} 26 {w*.45:.0f} 26 {w*.6:.0f} 0v-40z" fill="{C["ink2"]}"/>'
            f'<path d="M{-w/2} -10L0 {-w*.25:.0f}L{w/2} -10L0 {w*.15:.0f}z" fill="{col}"/>'
            f'<path d="M{w*.36:.0f} -4v54" stroke="{C["gold"]}" stroke-width="5"/><circle cx="{w*.36:.0f}" cy="54" r="9" fill="{C["gold"]}"/>')


def books(w=200):
    cols = [C["ind"], C["coral"], C["vio2"], C["sky2"]]
    s = []
    for i, c in enumerate(cols):
        ww = w * (1 - i * .08)
        y = -i * 34
        s.append(f'<rect x="{-ww/2 + (i%2)*8:.0f}" y="{y-30}" width="{ww:.0f}" height="30" rx="6" fill="{c}"/><rect x="{-ww/2+(i%2)*8+ww*.7:.0f}" y="{y-24}" width="{ww*.22:.0f}" height="18" fill="{C["paper"]}" opacity=".8"/>')
    return "".join(s)


def umbrella(r=110, col=None):
    col = col or C["ind2"]
    return (f'<path d="M0 -6v{r*.95:.0f}a20 20 0 0 1 -40 0" fill="none" stroke="{C["ink"]}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M{-r} 0a{r} {r*.9:.0f} 0 0 1 {2*r} 0q{-r*.25:.0f} -22 {-r*.5:.0f} 0q{-r*.25:.0f} -22 {-r*.5:.0f} 0q{-r*.25:.0f} -22 {-r*.5:.0f} 0q{-r*.25:.0f} -22 {-r*.5:.0f} 0z" fill="{col}"/>'
            f'<path d="M0 {-r*.9:.0f}q{-r*.28:.0f} {r*.4:.0f} {-r*.5:.0f} {r*.88:.0f}" stroke="{C["vio"]}" stroke-width="5" fill="none"/><path d="M0 {-r*.9:.0f}q{r*.28:.0f} {r*.4:.0f} {r*.5:.0f} {r*.88:.0f}" stroke="{C["vio"]}" stroke-width="5" fill="none"/>')


def box(w=180, col=None):
    col = col or C["lav"]
    h = w * .6
    return (f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="8" fill="{col}"/>'
            f'<path d="M{-w/2} {-h}l-26 -34h{w*.45:.0f}l26 34z" fill="{C["lav2"]}"/><path d="M{w/2} {-h}l26 -34h{-w*.45:.0f}l-26 34z" fill="{C["lav2"]}"/>'
            f'<rect x="{-w*.25:.0f}" y="{-h*.55:.0f}" width="{w*.5:.0f}" height="{h*.22:.0f}" rx="5" fill="{C["paper"]}"/>')


def scales_pans(w=220, tilt=-8, post=150):
    t = math.radians(tilt)
    L = w / 2
    ends = [(-L * math.cos(t), -post - L * math.sin(t)), (L * math.cos(t), -post + L * math.sin(t))]
    return [(x, y + 70) for x, y in ends], ends


def scales(w=220, tilt=-8, post=150):
    pans, ends = scales_pans(w, tilt, post)
    s = [f'<rect x="-8" y="{-post}" width="16" height="{post}" fill="{C["ink2"]}"/><rect x="-55" y="-10" width="110" height="18" rx="9" fill="{C["ink"]}"/>',
         f'<path d="M{ends[0][0]:.0f} {ends[0][1]:.0f}L{ends[1][0]:.0f} {ends[1][1]:.0f}" stroke="{C["ind"]}" stroke-width="12" stroke-linecap="round"/>']
    for (ex, ey), (px, py) in zip(ends, pans):
        s.append(f'<path d="M{ex:.0f} {ey:.0f}L{px-42:.0f} {py:.0f}M{ex:.0f} {ey:.0f}L{px+42:.0f} {py:.0f}" stroke="{C["lav"]}" stroke-width="3"/>')
        s.append(f'<path d="M{px-50:.0f} {py:.0f}h100a50 24 0 0 1 -100 0z" fill="{C["vio2"]}"/>')
    s.append(f'<circle cy="{-post}" r="13" fill="{C["gold"]}"/>')
    return "".join(s)


def magnifier(r=55, col=None):
    col = col or C["ind"]
    return (f'<path d="M{r*.7:.0f} {r*.7:.0f}l{r*.9:.0f} {r*.9:.0f}" stroke="{C["ink"]}" stroke-width="{r*.3:.0f}" stroke-linecap="round"/>'
            f'<circle r="{r}" fill="{col}"/><circle r="{r*.74:.0f}" fill="#dbeafe"/><path d="M{-r*.4:.0f} {-r*.2:.0f}a{r*.45:.0f} {r*.45:.0f} 0 0 1 {r*.35:.0f} -{r*.3:.0f}" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>')


def person(h=150, col=None):
    """faceless silhouette"""
    col = col or C["ind2"]
    return f'<circle cy="{-h*.78:.0f}" r="{h*.17:.0f}" fill="{col}"/><path d="M{-h*.3:.0f} 0v-{h*.25:.0f}a{h*.3:.0f} {h*.3:.0f} 0 0 1 {h*.6:.0f} 0v{h*.25:.0f}z" fill="{col}"/>'


def sun(r=55):
    s = [f'<circle r="{r}" fill="{C["gold"]}"/>']
    for i in range(10):
        a = math.radians(i * 36)
        s.append(f'<path d="M{(r+12)*math.cos(a):.0f} {(r+12)*math.sin(a):.0f}L{(r+32)*math.cos(a):.0f} {(r+32)*math.sin(a):.0f}" stroke="{C["gold"]}" stroke-width="10" stroke-linecap="round"/>')
    s.append(f'<circle r="{r*.7:.0f}" fill="{C["gold3"]}"/>')
    return "".join(s)


def cloud(w=160, col=None):
    col = col or "#fff"
    return f'<path d="M{-w/2:.0f} 0a{w*.18:.0f} {w*.18:.0f} 0 0 1 {w*.2:.0f} -{w*.2:.0f}a{w*.26:.0f} {w*.26:.0f} 0 0 1 {w*.48:.0f} -{w*.06:.0f}a{w*.18:.0f} {w*.18:.0f} 0 0 1 {w*.32:.0f} {w*.26:.0f}z" fill="{col}"/>'


def arrow(l=120, col=None, angle=-40, w=18):
    col = col or C["coral"]
    return (f'<g transform="rotate({angle})"><rect x="{-l/2}" y="{-w/2}" width="{l-30}" height="{w}" rx="{w/2}" fill="{col}"/>'
            f'<path d="M{l/2-40} {-w*1.7:.0f}L{l/2} 0L{l/2-40} {w*1.7:.0f}z" fill="{col}" stroke="{col}" stroke-width="8" stroke-linejoin="round"/></g>')


def bulb(h=170, col=None, glow=True):
    col = col or C["gold3"]
    r = h * .33
    s = ''
    if glow:
        for i in range(7):
            a = math.radians(-90 + (i - 3) * 30)
            s += f'<path d="M{(r+16)*math.cos(a):.0f} {-h*.2+(r+16)*math.sin(a):.0f}L{(r+38)*math.cos(a):.0f} {-h*.2+(r+38)*math.sin(a):.0f}" stroke="{C["gold"]}" stroke-width="8" stroke-linecap="round"/>'
    s += (f'<path d="M{-r:.0f} {-h*.2:.0f}a{r:.0f} {r:.0f} 0 1 1 {2*r:.0f} 0c0 {r*.5:.0f} -{r*.4:.0f} {r*.7:.0f} -{r*.42:.0f} {r*1.05:.0f}h-{r*1.16:.0f}c0 -{r*.35:.0f} -{r*.42:.0f} -{r*.55:.0f} -{r*.42:.0f} -{r*1.05:.0f}z" fill="{col}"/>'
          f'<path d="M-14 {-h*.18:.0f}l8 30M14 {-h*.18:.0f}l-8 30" stroke="{C["gold2"]}" stroke-width="5" fill="none"/>'
          f'<rect x="{-r*.55:.0f}" y="{h*.25:.0f}" width="{r*1.1:.0f}" height="{h*.2:.0f}" rx="8" fill="{C["ind2"]}"/>'
          f'<path d="M{-r*.55:.0f} {h*.32:.0f}h{r*1.1:.0f}" stroke="{C["lav"]}" stroke-width="4"/><path d="M-14 {h*.47:.0f}h28" stroke="{C["ink"]}" stroke-width="10" stroke-linecap="round"/>'
          f'<ellipse cx="{-r*.45:.0f}" cy="{-h*.32:.0f}" rx="{r*.15:.0f}" ry="{r*.25:.0f}" fill="#fff" opacity=".7"/>')
    return s


def plug(l=120):
    return (f'<path d="M0 30c0 60 -70 40 -90 80" fill="none" stroke="{C["ink"]}" stroke-width="10" stroke-linecap="round"/>'
            f'<rect x="-40" y="-40" width="80" height="74" rx="18" fill="{C["ind"]}"/>'
            f'<rect x="-26" y="-74" width="14" height="38" rx="5" fill="{C["lav"]}"/><rect x="12" y="-74" width="14" height="38" rx="5" fill="{C["lav"]}"/>')


def meter(r=80):
    return (f'<path d="M{-r} 20a{r} {r} 0 0 1 {2*r} 0z" fill="{C["paper"]}"/>'
            f'<path d="M{-r*.8:.0f} 20a{r*.8:.0f} {r*.8:.0f} 0 0 1 {r*.4:.0f} -{r*.69:.0f}" stroke="{C["sky"]}" stroke-width="14" fill="none"/>'
            f'<path d="M{-r*.4:.0f} {20-r*.69:.0f}a{r*.8:.0f} {r*.8:.0f} 0 0 1 {r*.8:.0f} 0" stroke="{C["gold"]}" stroke-width="14" fill="none"/>'
            f'<path d="M{r*.4:.0f} {20-r*.69:.0f}a{r*.8:.0f} {r*.8:.0f} 0 0 1 {r*.4:.0f} {r*.69:.0f}" stroke="{C["coral"]}" stroke-width="14" fill="none"/>'
            f'<path d="M0 20L{r*.45:.0f} -{r*.4:.0f}" stroke="{C["ink"]}" stroke-width="8" stroke-linecap="round"/><circle cy="20" r="12" fill="{C["ink"]}"/>')


def tv(w=220):
    h = w * .6
    return (f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="14" fill="{C["ink"]}"/>'
            f'<rect x="{-w/2+12}" y="{-h+12}" width="{w-24}" height="{h-24}" rx="6" fill="{C["sky"]}"/>'
            f'<path d="M{-w/2+12} {-30}l{w*.25:.0f} -{h*.35:.0f}l{w*.15:.0f} {h*.2:.0f}l{w*.2:.0f} -{h*.3:.0f}l{w*.32:.0f} {h*.45:.0f}v18h{-w+24}z" fill="{C["lav"]}"/>'
            f'<circle cx="{w*.22:.0f}" cy="{-h*.7:.0f}" r="14" fill="{C["gold3"]}"/>'
            f'<path d="M-30 0l-14 26M30 0l14 26" stroke="{C["ink"]}" stroke-width="9" stroke-linecap="round"/>')


def washing_machine(w=150):
    return (f'<rect x="{-w/2}" y="{-w*1.1:.0f}" width="{w}" height="{w*1.1:.0f}" rx="14" fill="{C["paper"]}"/>'
            f'<rect x="{-w/2}" y="{-w*1.1:.0f}" width="{w}" height="30" rx="14" fill="{C["lav2"]}"/>'
            f'<circle cx="{w/2-24}" cy="{-w*1.1+15:.0f}" r="7" fill="{C["coral"]}"/>'
            f'<circle cy="{-w*.48:.0f}" r="{w*.33:.0f}" fill="{C["ind2"]}"/><circle cy="{-w*.48:.0f}" r="{w*.24:.0f}" fill="{C["sky"]}"/><path d="M{-w*.2:.0f} {-w*.42:.0f}q{w*.2:.0f} -20 {w*.4:.0f} 0" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/>')


def bank(w=200):
    h = w * .7
    s = [f'<path d="M{-w/2-10} {-h*.7:.0f}L0 {-h-10:.0f}L{w/2+10} {-h*.7:.0f}z" fill="{C["ind"]}" stroke="{C["ind"]}" stroke-width="12" stroke-linejoin="round"/>',
         f'<rect x="{-w/2}" y="{-h*.7:.0f}" width="{w}" height="16" fill="{C["ind2"]}"/>', f'<rect x="{-w/2-14}" y="-18" width="{w+28}" height="18" rx="4" fill="{C["ind2"]}"/>',
         f'<circle cy="{-h*.83:.0f}" r="12" fill="{C["gold"]}"/>']
    for i in range(4):
        x = -w / 2 + 18 + i * (w - 36) / 3
        s.append(f'<rect x="{x-11:.0f}" y="{-h*.7+16:.0f}" width="22" height="{h*.7-34:.0f}" fill="{C["lav2"]}"/>')
    return "".join(s)


def jar(h=150, fill_col=None, level=.6):
    w = h * .75
    fill_col = fill_col or C["gold"]
    return (f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="22" fill="#fff" opacity=".85"/>'
            f'<rect x="{-w/2+8}" y="{-h*level:.0f}" width="{w-16}" height="{h*level-8:.0f}" rx="16" fill="{fill_col}"/>'
            f'<rect x="{-w/2-6}" y="{-h-16}" width="{w+12}" height="24" rx="8" fill="{C["vio"]}"/>'
            f'<rect x="{-w/2+16}" y="{-h+22}" width="10" height="{h*.3:.0f}" rx="5" fill="#fff" opacity=".9"/>')


def lifebuoy(r=80):
    return (f'<circle r="{r}" fill="{C["paper"]}"/><circle r="{r*.5:.0f}" fill="{C["pale"]}"/>'
            + "".join(f'<path d="M{r*math.cos(math.radians(a)):.0f} {r*math.sin(math.radians(a)):.0f}A{r} {r} 0 0 1 {r*math.cos(math.radians(a+40)):.0f} {r*math.sin(math.radians(a+40)):.0f}L{r*.5*math.cos(math.radians(a+40)):.0f} {r*.5*math.sin(math.radians(a+40)):.0f}A{r*.5:.0f} {r*.5:.0f} 0 0 0 {r*.5*math.cos(math.radians(a)):.0f} {r*.5*math.sin(math.radians(a)):.0f}z" fill="{C["coral"]}"/>' for a in (25, 115, 205, 295))
            + f'<circle r="{r*.5:.0f}" fill="none" stroke="{C["coral2"]}" stroke-width="3"/>')


def target(r=90):
    return (f'<circle r="{r}" fill="{C["ind"]}"/><circle r="{r*.75:.0f}" fill="{C["paper"]}"/><circle r="{r*.5:.0f}" fill="{C["ind2"]}"/>'
            f'<circle r="{r*.25:.0f}" fill="{C["coral"]}"/>')


def dart(l=130):
    return (f'<path d="M0 0L{l*.7:.0f} -{l*.7:.0f}" stroke="{C["ink"]}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{l*.6:.0f} -{l*.6:.0f}l{l*.05:.0f} -{l*.3:.0f}l{l*.2:.0f} {l*.12:.0f}z" fill="{C["vio"]}"/><path d="M{l*.6:.0f} -{l*.6:.0f}l{l*.3:.0f} -{l*.05:.0f}l-{l*.12:.0f} {l*.2:.0f}z" fill="{C["vio2"]}"/>')


def scissors(s=1):
    return (f'<path d="M-70 -50L60 30M-70 50L60 -30" stroke="{C["ind2"]}" stroke-width="14" stroke-linecap="round"/>'
            f'<circle cx="-86" cy="-58" r="24" fill="none" stroke="{C["coral"]}" stroke-width="12"/><circle cx="-86" cy="58" r="24" fill="none" stroke="{C["coral"]}" stroke-width="12"/>'
            f'<circle r="7" cx="-28" fill="{C["ink"]}"/>')


def chain(n=4, col=None):
    col = col or C["lav"]
    s = []
    for i in range(n):
        s.append(f'<rect x="{i*52-26}" y="-18" width="70" height="36" rx="18" fill="none" stroke="{col if i%2==0 else C["ind2"]}" stroke-width="12"/>')
    return "".join(s)


def building(w=110, h=230, col=None, lit=True, seed=1):
    col = col or C["ind"]
    rng = random.Random(seed)
    s = [f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="6" fill="{col}"/>']
    for r in range(int((h - 30) / 36)):
        for c in range(3):
            on = lit and rng.random() < .45
            s.append(f'<rect x="{-w/2+14+c*(w-28)/3+2:.0f}" y="{-h+20+r*36}" width="{(w-28)/3-8:.0f}" height="20" rx="3" fill="{C["gold3"] if on else C["ink2"]}"/>')
    return "".join(s)


def punch_card(w=130, h=180):
    s = [f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="8" fill="{C["paper"]}"/>', f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="30" rx="8" fill="{C["sky2"]}"/>']
    for i in range(6):
        y = -h / 2 + 48 + i * 22
        s.append(f'<rect x="{-w/2+14}" y="{y}" width="{w*.3:.0f}" height="9" rx="4" fill="{C["lav2"]}"/><rect x="{w/2-14-w*.36:.0f}" y="{y}" width="{w*.36:.0f}" height="9" rx="4" fill="{C["ind2"] if i<4 else C["lav2"]}"/>')
    return "".join(s)


def time_clock(w=170):
    return (f'<rect x="{-w/2}" y="{-w*1.1:.0f}" width="{w}" height="{w*1.1:.0f}" rx="16" fill="{C["ind"]}"/>'
            f'<g transform="translate(0 {-w*.75:.0f})">{clock(w*.3, rim=C["ind2"], hands=(90, 0))}</g>'
            f'<rect x="{-w*.32:.0f}" y="{-w*.35:.0f}" width="{w*.64:.0f}" height="14" rx="7" fill="{C["ink"]}"/>')


def mic(h=200):
    return (f'<path d="M-46 -20a46 46 0 0 0 92 0" fill="none" stroke="{C["ink"]}" stroke-width="9" stroke-linecap="round"/><path d="M0 26v40M-30 70h60" stroke="{C["ink"]}" stroke-width="9" stroke-linecap="round"/>'
            f'<rect x="-32" y="-110" width="64" height="120" rx="32" fill="{C["vio"]}"/><path d="M-32 -60h64M-32 -40h64" stroke="{C["vio2"]}" stroke-width="6"/>'
            f'<ellipse cx="-14" cy="-86" rx="6" ry="12" fill="#fff" opacity=".5"/>')


def note(h=90, col=None):
    col = col or C["ind2"]
    return f'<ellipse cx="-14" cy="0" rx="18" ry="13" fill="{col}" transform="rotate(-20 -14 0)"/><path d="M2 -4v-{h*.8:.0f}l{h*.4:.0f} {h*.15:.0f}v{h*.2:.0f}l-{h*.4:.0f} -{h*.15:.0f}" fill="{col}" stroke="{col}" stroke-width="8" stroke-linejoin="round"/>'


def lantern(h=160, col=None):
    col = col or C["coral"]
    w = h * .7
    return (f'<path d="M0 {-h*.62:.0f}v-30" stroke="{C["ink"]}" stroke-width="5"/>'
            f'<rect x="{-w*.3:.0f}" y="{-h*.62:.0f}" width="{w*.6:.0f}" height="16" rx="5" fill="{C["gold2"]}"/><rect x="{-w*.3:.0f}" y="{h*.42:.0f}" width="{w*.6:.0f}" height="16" rx="5" fill="{C["gold2"]}"/>'
            f'<ellipse rx="{w/2:.0f}" ry="{h*.48:.0f}" fill="{col}"/>'
            f'<ellipse rx="{w*.22:.0f}" ry="{h*.48:.0f}" fill="none" stroke="{C["coral2"]}" stroke-width="5"/>'
            f'<path d="M0 {h*.58:.0f}v40M-8 {h*.58+30:.0f}h16" stroke="{C["gold"]}" stroke-width="6"/>')


def zodiac_wheel(r=110):
    s = [f'<circle r="{r}" fill="{C["ind"]}"/><circle r="{r*.82:.0f}" fill="{C["ind2"]}"/><circle r="{r*.4:.0f}" fill="{C["vio"]}"/>']
    for i in range(12):
        a = math.radians(i * 30)
        s.append(f'<path d="M{r*.4*math.cos(a):.0f} {r*.4*math.sin(a):.0f}L{r*.82*math.cos(a):.0f} {r*.82*math.sin(a):.0f}" stroke="{C["lav"]}" stroke-width="3"/>')
        b = a + math.radians(15)
        s.append(f'<circle cx="{r*.62*math.cos(b):.0f}" cy="{r*.62*math.sin(b):.0f}" r="{r*.06:.1f}" fill="{C["gold3"] if i%3==0 else C["lav2"]}"/>')
        s.append(f'<circle cx="{r*.91*math.cos(b):.0f}" cy="{r*.91*math.sin(b):.0f}" r="3.5" fill="{C["lav2"]}"/>')
    # yin-yang-ish center swirl
    s.append(f'<path d="M0 {-r*.3:.0f}a{r*.15:.0f} {r*.15:.0f} 0 0 1 0 {r*.3:.0f}a{r*.15:.0f} {r*.15:.0f} 0 0 0 0 {r*.3:.0f}a{r*.3:.0f} {r*.3:.0f} 0 0 1 0 -{r*.6:.0f}z" fill="{C["gold3"]}" transform="translate(0 {r*.0:.0f})"/>')
    return "".join(s)


def flower(r=50, col=None, center=None):
    col = col or C["pink"]; center = center or C["gold"]
    s = []
    for i in range(6):
        a = i * 60
        s.append(f'<ellipse cx="0" cy="{-r*.55:.0f}" rx="{r*.32:.0f}" ry="{r*.5:.0f}" fill="{col}" transform="rotate({a})"/>')
    s.append(f'<circle r="{r*.3:.0f}" fill="{center}"/>')
    return "".join(s)


def cycle_ring(r=110):
    s = [f'<circle r="{r}" fill="none" stroke="{C["lav2"]}" stroke-width="22"/>',
         f'<path d="M{r*math.cos(math.radians(-30)):.0f} {r*math.sin(math.radians(-30)):.0f}A{r} {r} 0 0 1 {r*math.cos(math.radians(40)):.0f} {r*math.sin(math.radians(40)):.0f}" stroke="{C["pink"]}" stroke-width="22" fill="none" stroke-linecap="round"/>',
         f'<path d="M{r*math.cos(math.radians(160)):.0f} {r*math.sin(math.radians(160)):.0f}A{r} {r} 0 0 1 {r*math.cos(math.radians(205)):.0f} {r*math.sin(math.radians(205)):.0f}" stroke="{C["coral"]}" stroke-width="22" fill="none" stroke-linecap="round"/>']
    for i in range(28):
        a = math.radians(i * 360 / 28)
        s.append(f'<circle cx="{r*math.cos(a):.0f}" cy="{r*math.sin(a):.0f}" r="3" fill="#fff"/>')
    return "".join(s)


def pulse_line(w=260, col=None):
    col = col or C["ind"]
    return f'<path d="M{-w/2} 0h{w*.25:.0f}l14 -30l20 70l22 -100l18 80l12 -20h{w*.25:.0f}" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'


def shop(w=210):
    h = w * .75
    s = [f'<rect x="{-w/2+8}" y="{-h}" width="{w-16}" height="{h}" rx="6" fill="{C["paper"]}"/>']
    n = 6
    sw = w / n
    for i in range(n):
        s.append(f'<path d="M{-w/2+i*sw:.0f} {-h-10:.0f}h{sw:.0f}v34a{sw/2:.0f} {sw/2:.0f} 0 0 1 -{sw:.0f} 0z" fill="{C["ind2"] if i%2==0 else C["lav2"]}"/>')
    s.append(f'<rect x="{-w/2-6}" y="{-h-30:.0f}" width="{w+12}" height="22" rx="6" fill="{C["vio"]}"/>')
    s.append(f'<rect x="{-w*.36:.0f}" y="{-h*.45:.0f}" width="{w*.38:.0f}" height="{h*.3:.0f}" rx="5" fill="{C["sky"]}"/><rect x="{w*.1:.0f}" y="{-h*.55:.0f}" width="{w*.26:.0f}" height="{h*.55:.0f}" rx="5" fill="{C["ind"]}"/>')
    return "".join(s)


def cart(w=200):
    return (f'<path d="M{-w/2-20} {-w*.5:.0f}h30l30 {w*.48:.0f}h{w*.6:.0f}l26 -{w*.36:.0f}" fill="none" stroke="{C["ink"]}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="{-w*.3:.0f}" y="{-w*.55:.0f}" width="{w*.32:.0f}" height="{w*.3:.0f}" rx="6" fill="{C["coral"]}"/>'
            f'<rect x="{w*.04:.0f}" y="{-w*.48:.0f}" width="{w*.26:.0f}" height="{w*.23:.0f}" rx="6" fill="{C["sky"]}"/>'
            f'<circle cx="{-w*.12:.0f}" cy="{-w*.62:.0f}" r="{w*.08:.0f}" fill="{C["gold"]}"/>'
            f'<path d="M{-w*.3:.0f} {-w*.24:.0f}h{w*.66:.0f}" stroke="{C["ink"]}" stroke-width="8"/>'
            f'<circle cx="{-w*.2:.0f}" cy="0" r="14" fill="{C["ink"]}"/><circle cx="{w*.25:.0f}" cy="0" r="14" fill="{C["ink"]}"/>')


def balloon(r=55, col=None):
    col = col or C["coral"]
    return (f'<path d="M0 {r*1.1:.0f}q-16 40 8 80" stroke="{C["ink"]}" stroke-width="3" fill="none"/>'
            f'<ellipse rx="{r*.85:.0f}" ry="{r}" fill="{col}"/><path d="M-8 {r*.98:.0f}h16l-8 14z" fill="{col}"/><ellipse cx="{-r*.35:.0f}" cy="{-r*.4:.0f}" rx="{r*.15:.0f}" ry="{r*.25:.0f}" fill="#fff" opacity=".5"/>')


def coin_tree(h=230):
    s = [f'<path d="M-14 0q4 -{h*.4:.0f} 0 -{h*.55:.0f}h28q-4 {h*.15:.0f} 0 {h*.55:.0f}z" fill="{C["ink2"]}"/>',
         f'<path d="M0 -{h*.45:.0f}q-40 -20 -60 -60M4 -{h*.5:.0f}q40 -20 56 -64" stroke="{C["ink2"]}" stroke-width="10" fill="none" stroke-linecap="round"/>',
         f'<circle cy="-{h*.72:.0f}" r="{h*.3:.0f}" fill="{C["vio2"]}"/><circle cx="-{h*.22:.0f}" cy="-{h*.62:.0f}" r="{h*.2:.0f}" fill="{C["ind2"]}"/><circle cx="{h*.22:.0f}" cy="-{h*.64:.0f}" r="{h*.2:.0f}" fill="{C["vio"]}"/>']
    for (x, y) in [(-.25, -.7), (.05, -.88), (.22, -.7), (-.05, -.6), (.3, -.5), (-.3, -.5)]:
        s.append(f'<g transform="translate({x*h:.0f} {y*h:.0f})">{coin(h*.06)}</g>')
    return "".join(s)


def pie(r=100, parts=(.5, .3, .2), cols=None):
    cols = cols or [C["ind"], C["coral"], C["sky"]]
    s, a0 = [], -90
    for p, c in zip(parts, cols):
        a1 = a0 + p * 360
        large = 1 if p > .5 else 0
        x0, y0 = r * math.cos(math.radians(a0)), r * math.sin(math.radians(a0))
        x1, y1 = r * math.cos(math.radians(a1)), r * math.sin(math.radians(a1))
        s.append(f'<path d="M0 0L{x0:.1f} {y0:.1f}A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f}z" fill="{c}" stroke="{C["paper"]}" stroke-width="6" stroke-linejoin="round"/>')
        a0 = a1
    s.append(f'<circle r="{r*.35:.0f}" fill="{C["paper"]}"/>')
    return "".join(s)


def stairs(n=5, w=240, h=150, col=None, down=True):
    col = col or C["ind2"]
    s = []
    sw = w / n
    for i in range(n):
        hh = h * ((n - i) / n if down else (i + 1) / n)
        s.append(f'<rect x="{-w/2+i*sw:.0f}" y="{-hh:.0f}" width="{sw-6:.0f}" height="{hh:.0f}" rx="6" fill="{[C["ind"],C["ind2"],C["vio2"],C["lav"],C["lav2"]][i%5] if down else [C["lav2"],C["lav"],C["vio2"],C["ind2"],C["ind"]][i%5]}"/>')
    return "".join(s)


def beach_chair():
    return (f'<path d="M-70 0l60 -120M40 0l-30 -60" stroke="{C["ink2"]}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M-60 -10l52 -104l40 16l-46 92z" fill="{C["sky"]}"/><path d="M-50 -30l40 -80M-36 -24l40 -80" stroke="#fff" stroke-width="10" opacity=".8"/>'
            f'<path d="M-90 -40h120" stroke="{C["ink2"]}" stroke-width="10" stroke-linecap="round"/><path d="M-60 -40l-20 40" stroke="{C["ink2"]}" stroke-width="10" stroke-linecap="round"/>')


def parasol(r=130):
    return (f'<path d="M0 -{r*.6:.0f}v{r*1.6:.0f}" stroke="{C["ink2"]}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M-{r} -{r*.4:.0f}Q0 -{r*1.4:.0f} {r} -{r*.4:.0f}z" fill="{C["coral"]}"/>'
            f'<path d="M-{r*.33:.0f} -{r*.4:.0f}Q0 -{r*1.4:.0f} {r*.33:.0f} -{r*.4:.0f}z" fill="{C["paper"]}"/>')


def map_card(w=230, h=150):
    return (f'<path d="M{-w/2} {-h/2+10}l{w/3:.0f} -14l{w/3:.0f} 14l{w/3:.0f} -14v{h}l{-w/3:.0f} 14l{-w/3:.0f} -14l{-w/3:.0f} 14z" fill="{C["paper"]}"/>'
            f'<path d="M{-w/2+w/3:.0f} {-h/2-4}v{h}M{-w/2+2*w/3:.0f} {-h/2+10}v{h}" stroke="{C["lav2"]}" stroke-width="4"/>'
            f'<path d="M{-w*.38:.0f} {h*.25:.0f}c30 -10 30 -60 70 -50s40 40 80 10" stroke="{C["coral"]}" stroke-width="6" fill="none" stroke-dasharray="12 10" stroke-linecap="round"/>'
            f'<circle cx="{-w*.38:.0f}" cy="{h*.25:.0f}" r="9" fill="{C["ind"]}"/>')


def stethoscope():
    return (f'<path d="M-50 -100v60a50 50 0 0 0 100 0v-60" fill="none" stroke="{C["ind"]}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M0 10v40c0 40 70 40 70 0v-20" fill="none" stroke="{C["ind"]}" stroke-width="12" stroke-linecap="round"/>'
            f'<circle cx="70" cy="18" r="26" fill="{C["lav"]}"/><circle cx="70" cy="18" r="14" fill="{C["ind2"]}"/>'
            f'<circle cx="-50" cy="-104" r="9" fill="{C["ink"]}"/><circle cx="50" cy="-104" r="9" fill="{C["ink"]}"/>')


def clipboard(w=170, h=220, cross=False):
    s = [f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="14" fill="{C["vio"]}"/>',
         f'<rect x="{-w/2+12}" y="{-h/2+20}" width="{w-24}" height="{h-32}" rx="8" fill="{C["paper"]}"/>',
         f'<rect x="-34" y="{-h/2-12}" width="68" height="30" rx="10" fill="{C["ink"]}"/>']
    y0 = -h / 2 + 50
    if cross:
        s.append(f'<path d="M-14 {y0-6}h28v20h20v28h-20v20h-28v-20h-20v-28h20z" fill="{C["coral"]}"/>')
        y0 += 80
    for i in range(4 if not cross else 2):
        s.append(f'<circle cx="{-w/2+34}" cy="{y0+i*34+4}" r="9" fill="{C["ind2"] if i%2==0 else C["lav"]}"/><rect x="{-w/2+52}" y="{y0+i*34}" width="{w*.5:.0f}" height="9" rx="4.5" fill="{C["lav2"]}"/>')
    return "".join(s)


def scroll_diploma(w=220):
    return (f'<rect x="{-w/2}" y="-36" width="{w}" height="72" rx="10" fill="{C["paper"]}"/>'
            f'<ellipse cx="{-w/2}" cy="0" rx="16" ry="36" fill="{C["lav2"]}"/><ellipse cx="{w/2}" cy="0" rx="16" ry="36" fill="{C["lav"]}"/>'
            f'<rect x="-14" y="-36" width="28" height="72" fill="{C["coral"]}"/><path d="M-14 30l-10 40 18 -12 8 16 8 -16 18 12 -10 -40z" fill="{C["coral2"]}"/>')


def ink_pot():
    return (f'<rect x="-50" y="-70" width="100" height="70" rx="16" fill="{C["ind"]}"/><rect x="-26" y="-94" width="52" height="30" rx="6" fill="{C["ind2"]}"/>'
            f'<rect x="-36" y="-50" width="72" height="30" rx="6" fill="{C["lav"]}"/>')


def pen(l=220):
    return (f'<rect x="{-l/2}" y="-14" width="{l*.7:.0f}" height="28" rx="14" fill="{C["vio"]}"/>'
            f'<rect x="{-l/2+20}" y="-22" width="{l*.35:.0f}" height="8" rx="4" fill="{C["gold"]}"/>'
            f'<path d="M{l*.2:.0f} -14L{l/2:.0f} 0L{l*.2:.0f} 14z" fill="{C["ind"]}"/><path d="M{l*.4:.0f} -4L{l/2:.0f} 0L{l*.4:.0f} 4z" fill="{C["gold"]}"/>')


def lined_paper(w=230, h=260, squiggle=True):
    s = [f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="10" fill="{C["paper"]}"/>',
         f'<path d="M{-w/2+34} {-h/2}v{h}" stroke="{C["pink"]}" stroke-width="3"/>']
    for i in range(9):
        y = -h / 2 + 34 + i * 25
        s.append(f'<path d="M{-w/2+10} {y}h{w-20}" stroke="{C["lav2"]}" stroke-width="2.5"/>')
        if squiggle and i < 7:
            ln = w * (.68 if i % 3 != 2 else .45)
            d = f'M{-w/2+44} {y-6}' + "".join(f'q6 -10 12 0t12 0' for _ in range(int(ln / 24)))
            s.append(f'<path d="{d}" stroke="{C["ind2"]}" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    return "".join(s)


def compass_tool():
    return (f'<circle cy="-110" r="14" fill="{C["ink"]}"/><path d="M0 -100L-60 60M0 -100L60 60" stroke="{C["ind"]}" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M-60 60l-6 22M60 60l4 22" stroke="{C["ink"]}" stroke-width="6" stroke-linecap="round"/><path d="M-36 0h72" stroke="{C["lav"]}" stroke-width="8"/>')


def triangle_ruler(s=180):
    return (f'<path d="M{-s/2} {s/2}L{-s/2} {-s/2}L{s/2} {s/2}z" fill="{C["sky"]}" opacity=".9"/>'
            f'<path d="M{-s/2+30} {s/2-20}L{-s/2+30} {-s/2+70}L{s/2-70} {s/2-20}z" fill="{C["pale"]}"/>'
            + "".join(f'<path d="M{-s/2} {s/2-12-i*16}h{10 if i%2 else 18}" stroke="{C["ink2"]}" stroke-width="3"/>' for i in range(10)))


def atom(r=70):
    return (f'<ellipse rx="{r}" ry="{r*.36:.0f}" fill="none" stroke="{C["vio"]}" stroke-width="7"/>'
            f'<ellipse rx="{r}" ry="{r*.36:.0f}" fill="none" stroke="{C["ind2"]}" stroke-width="7" transform="rotate(60)"/>'
            f'<ellipse rx="{r}" ry="{r*.36:.0f}" fill="none" stroke="{C["sky2"]}" stroke-width="7" transform="rotate(-60)"/>'
            f'<circle r="{r*.18:.0f}" fill="{C["coral"]}"/>')


def word_blocks(w=240, h=170):
    rng = random.Random(4)
    s = [f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="14" fill="{C["paper"]}"/>']
    y = -h / 2 + 24
    for line in range(5):
        x = -w / 2 + 20
        while True:
            ww = rng.randint(24, 60)
            if x + ww > w / 2 - 20: break
            col = C["vio2"] if rng.random() < .15 else C["lav"]
            s.append(f'<rect x="{x}" y="{y}" width="{ww}" height="14" rx="7" fill="{col}"/>')
            x += ww + 10
        y += 27
    s.append(f'<rect x="{x-4}" y="{y-30}" width="5" height="22" fill="{C["coral2"]}"/>')
    return "".join(s)


def tally(n=4):
    return "".join(f'<path d="M{i*22} -40v80" stroke="{C["ind"]}" stroke-width="10" stroke-linecap="round"/>' for i in range(n)) + f'<path d="M-16 30L{(n-1)*22+16} -30" stroke="{C["coral2"]}" stroke-width="10" stroke-linecap="round"/>'


def dish_steam():
    return ''


def mountain_flag(w=260):
    return (f'<path d="M{-w/2} 0L{-w*.1:.0f} {-w*.55:.0f}L{w*.12:.0f} {-w*.25:.0f}L{w*.25:.0f} {-w*.4:.0f}L{w/2} 0z" fill="{C["ind2"]}"/>'
            f'<path d="M{-w*.1:.0f} {-w*.55:.0f}L{-w*.2:.0f} {-w*.4:.0f}l20 8l16 -10l14 12l14 -6z" fill="{C["paper"]}"/>'
            f'<path d="M{-w*.1:.0f} {-w*.55:.0f}v-70" stroke="{C["ink"]}" stroke-width="6"/><path d="M{-w*.1+3:.0f} {-w*.55-70:.0f}l50 16l-50 16z" fill="{C["coral"]}"/>')


def ladder(h=220):
    s = [f'<path d="M-40 0L-24 -{h}M40 0L24 -{h}" stroke="{C["vio"]}" stroke-width="12" stroke-linecap="round"/>']
    for i in range(1, 6):
        y = -i * h / 6
        s.append(f'<path d="M{-40+16*i/6:.0f} {y:.0f}H{40-16*i/6:.0f}" stroke="{C["vio2"]}" stroke-width="10" stroke-linecap="round"/>')
    return "".join(s)


def family(col1=None):
    return (place(person(150, C["ind"]), -60, 0) + place(person(140, C["vio2"]), 50, 0)
            + place(person(90, C["sky2"]), -5, 0) + place(person(75, C["coral"]), 100, 0))


def ring(r=50):
    return (f'<circle r="{r}" fill="none" stroke="{C["gold"]}" stroke-width="{r*.24:.0f}"/>'
            f'<path d="M-{r*.3:.0f} -{r*1.15:.0f}l{r*.3:.0f} -{r*.3:.0f}l{r*.3:.0f} {r*.3:.0f}l-{r*.3:.0f} {r*.35:.0f}z" fill="{C["sky"]}"/>')


def shield(h=170, col=None, check=True):
    col = col or C["ind"]
    w = h * .8
    s = f'<path d="M0 {-h/2}L{w/2:.0f} {-h*.34:.0f}v{h*.3:.0f}c0 {h*.3:.0f} -{w*.25:.0f} {h*.45:.0f} -{w/2:.0f} {h*.54:.0f}c-{w*.25:.0f} -{h*.09:.0f} -{w/2:.0f} -{h*.24:.0f} -{w/2:.0f} -{h*.54:.0f}v-{h*.3:.0f}z" fill="{col}"/>'
    s += f'<path d="M0 {-h*.38:.0f}L{w*.36:.0f} {-h*.26:.0f}v{h*.22:.0f}c0 {h*.24:.0f} -{w*.18:.0f} {h*.36:.0f} -{w*.36:.0f} {h*.43:.0f}z" fill="{C["ind2"]}"/>'
    if check:
        s += f'<path d="M-{w*.2:.0f} 0l{w*.14:.0f} {h*.13:.0f}l{w*.26:.0f} -{h*.24:.0f}" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    return s


def crown(w=120):
    return (f'<path d="M{-w/2} 0l-6 -{w*.5:.0f}l{w*.27:.0f} {w*.25:.0f}l{w*.23:.0f} -{w*.4:.0f}l{w*.23:.0f} {w*.4:.0f}l{w*.27:.0f} -{w*.25:.0f}l-6 {w*.5:.0f}z" fill="{C["gold"]}" stroke="{C["gold"]}" stroke-width="8" stroke-linejoin="round"/>'
            f'<rect x="{-w/2}" y="-4" width="{w}" height="14" rx="5" fill="{C["gold2"]}"/><circle cy="-{w*.15:.0f}" r="8" fill="{C["coral"]}"/>')


def snowball_curve(w=280, h=170):
    return (f'<path d="M{-w/2} 0Q{w*.2:.0f} 0 {w/2} -{h}" fill="none" stroke="{C["vio"]}" stroke-width="12" stroke-linecap="round"/>'
            + "".join(f'<g transform="translate({x:.0f} {y:.0f})">{coin(r)}</g>' for x, y, r in [(-w*.38, -14, 14), (-w*.1, -22, 18), (w*.15, -52, 24), (w*.36, -112, 32)]))


def dice(s=80, pips=5):
    p = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[pips]
    return f'<rect x="{-s/2}" y="{-s/2}" width="{s}" height="{s}" rx="{s*.2:.0f}" fill="{C["paper"]}"/>' + "".join(f'<circle cx="{x*s*.27:.0f}" cy="{y*s*.27:.0f}" r="{s*.09:.0f}" fill="{C["ind"]}"/>' for x, y in p)


def road(w=700):
    return (f'<path d="M{-w/2} 0h{w}" stroke="{C["lav"]}" stroke-width="40" stroke-linecap="round"/>'
            f'<path d="M{-w/2+20} 0h{w-40}" stroke="#fff" stroke-width="6" stroke-dasharray="30 26" stroke-linecap="round"/>')
