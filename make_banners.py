# Exploration: four banner concepts for the top of the profile (dark, GitHub palette). Writes explore/banner-*.svg
import json, os, sys
W, H = 1200, 300
BG, BORDER, FG, DIM, MUTED, GREEN, BLUE, ORANGE, LINE = "#0d1117", "#30363d", "#e6edf3", "#7d8590", "#9198a1", "#3fb950", "#58a6ff", "#ffa657", "#21262d"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"

def frame(art, label):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Alejandro Rey. I build secure AI systems for real businesses, and teach people to build them the right way.">
<defs><pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{LINE}" stroke-width=".6"/></pattern></defs>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="url(#g)" opacity=".5"/>
<text x="60" y="96" fill="{DIM}" font-family="{MONO}" font-size="13" letter-spacing="2">REX FRAMES · {label}</text>
<text x="58" y="158" fill="{FG}" font-family="{SANS}" font-size="54" font-weight="700" letter-spacing="-1">Alejandro Rey</text>
<text x="60" y="200" fill="{MUTED}" font-family="{SANS}" font-size="20">I build secure AI systems for real businesses,</text>
<text x="60" y="228" fill="{MUTED}" font-family="{SANS}" font-size="20">and teach people to build them the right way.</text>
{art}
</svg>'''

def radar():
    cx, cy, R = 960, 150, 118
    blips = [(48, -62, BLUE, .14), (-74, 30, ORANGE, .55), (26, 86, GREEN, .78)]
    import math
    s = f'<g transform="translate({cx} {cy})" fill="none" stroke="{BORDER}" stroke-width="1">'
    s += ''.join(f'<circle r="{r}"/>' for r in (R / 3, 2 * R / 3, R)) + f'<path d="M{-R} 0H{R}M0 {-R}V{R}"/></g>'
    s += f'''<g transform="translate({cx} {cy})"><defs><linearGradient id="sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GREEN}" stop-opacity="0"/><stop offset="1" stop-color="{GREEN}" stop-opacity=".35"/></linearGradient></defs>
<g><path d="M0 0L{R} 0A{R} {R} 0 0 0 {R*math.cos(math.radians(-30)):.1f} {R*math.sin(math.radians(-30)):.1f}Z" fill="url(#sw)"/><line x2="{R}" stroke="{GREEN}" stroke-width="1.5"/>
<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="6s" repeatCount="indefinite"/></g>'''
    for x, y, col, k in blips:   # light up when the sweep passes their angle
        s += f'<circle cx="{x}" cy="{y}" r="4" fill="{col}" opacity="0"><animate attributeName="opacity" values="0;0;1;.15;0" keyTimes="0;{k:.2f};{k+.02:.2f};{min(k+.3,.98):.2f};1" dur="6s" repeatCount="indefinite"/></circle>'
    s += f'<circle r="4" fill="{FG}"/></g>'
    return frame(s, "SECURITY · AWS · AI")

def blueprint():
    house = json.load(open(os.path.join(sys.argv[1], "house.example.json")))
    sc, ox, oy = 17, 770, 56   # metres -> px
    P = lambda x, z: (ox + x * sc, oy + z * sc)
    s = f'<g stroke="{BLUE}" stroke-width="1.6" stroke-linecap="round" opacity=".85">'
    for x0, z0, x1, z1 in house["walls"]:
        a, b = P(x0, z0), P(x1, z1); s += f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>'
    s += '</g>'
    for n, _t, x0, z0, x1, z1 in house["rooms"]:
        c = P((x0 + x1) / 2, (z0 + z1) / 2); s += f'<text x="{c[0]}" y="{c[1]+4}" text-anchor="middle" fill="{DIM}" font-family="{MONO}" font-size="10">{n.upper()}</text>'
    r, m = P(*house["router"]), P(*house["mac"])
    s += f'<line x1="{r[0]}" y1="{r[1]}" x2="{m[0]}" y2="{m[1]}" stroke="{GREEN}" stroke-width="1.2" stroke-dasharray="3 5" opacity=".8"/>'
    s += f'<circle cx="{r[0]}" cy="{r[1]}" r="5" fill="{GREEN}"/><rect x="{m[0]-6}" y="{m[1]-6}" width="12" height="12" rx="2" fill="{FG}"/>'
    s += f'<circle r="3.5" fill="{GREEN}"><animateMotion dur="3s" repeatCount="indefinite" path="M{r[0]} {r[1]}L{m[0]} {m[1]}"/></circle>'
    s += f'<text x="{ox}" y="{oy + 11*sc + 26}" fill="{DIM}" font-family="{MONO}" font-size="11">HOME RADAR · WIFI MOTION SENSING · 1:100</text>'
    return frame(s, "OPEN SOURCE · AWS · AI")

def wall():
    cal = json.load(open(sys.argv[2]))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = [[d["contributionCount"] for d in w["contributionDays"]] for w in cal["weeks"]][-30:]
    nz = sorted(c for w in weeks for c in w if c); q = [nz[int(len(nz) * f)] for f in (.25, .5, .75)]
    lvl = lambda c: 0 if not c else 1 + sum(c > t for t in q)
    cols = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]
    P, C, gx, gy = 15, 12, 700, 66
    s = ''.join(f'<rect x="{gx + i*P}" y="{gy + j*P}" width="{C}" height="{C}" rx="2" fill="{cols[lvl(c)]}"/>' for i, w in enumerate(weeks) for j, c in enumerate(w))
    s += f'<text x="{gx}" y="{gy + 7*P + 30}" fill="{DIM}" font-family="{MONO}" font-size="12">{cal["totalContributions"]:,} contributions · last 12 months</text>'
    return frame(s, "SHIPPING EVERY DAY")

def arch():
    box = lambda x, y, w, t, sub, col=BORDER: f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="6" fill="#161b22" stroke="{col}"/><text x="{x+12}" y="{y+19}" fill="{FG}" font-family="{MONO}" font-size="12">{t}</text><text x="{x+12}" y="{y+35}" fill="{DIM}" font-family="{MONO}" font-size="10">{sub}</text>'
    s = f'<g stroke="{BORDER}" stroke-width="1.2" fill="none"><path d="M790 150H830"/><path d="M960 150H990"/><path d="M990 150V78H1010M990 150H1010M990 150V222H1010"/></g>'
    s += box(680, 128, 110, "Portal", "patients · staff") + box(830, 128, 130, "TLS proxy", "least-privilege IAM", BLUE)
    s += box(1010, 56, 150, "Postgres", "row-level security") + box(1010, 128, 150, "Bedrock", "Claude · under BAA", ORANGE) + box(1010, 200, 150, "S3", "AES-256 · versioned")
    s += f'<circle r="3.5" fill="{GREEN}"><animateMotion dur="4s" repeatCount="indefinite" path="M790 150H990V78H1010"/></circle>'
    s += f'<text x="680" y="272" fill="{DIM}" font-family="{MONO}" font-size="11">CloudTrail on everything · nightly backups, restore-tested</text>'
    return frame(s, "SECURE AI ON AWS")

os.makedirs("explore", exist_ok=True)
for name, fn in (("radar", radar), ("blueprint", blueprint), ("wall", wall), ("arch", arch)):
    open(f"explore/banner-{name}.svg", "w").write(fn())
print("ok")

# ---- round 2: banner 3 layout, right side = a simple overview built from a known component pattern
PANEL = "#161b22"
def pill(x, y, t, col=BORDER, fg=MUTED, size=12):
    w = len(t) * size * 0.62 + 20
    return f'<rect x="{x}" y="{y}" width="{w:.0f}" height="26" rx="13" fill="{PANEL}" stroke="{col}"/><text x="{x+10}" y="{y+17}" fill="{fg}" font-family="{MONO}" font-size="{size}">{t}</text>', w

def status():   # Linear/Vercel-style status list
    rows = [("Clinic OS", "secure AI on AWS · HIPAA", "private", GREEN), ("Home Radar", "WiFi motion sensing", "open source", BLUE), ("Claude From Zero", "learn to build with AI", "free course", ORANGE)]
    s = f'<rect x="690" y="52" width="460" height="196" rx="10" fill="{PANEL}" stroke="{BORDER}"/>'
    for i, (t, sub, tag, col) in enumerate(rows):
        y = 52 + i * 65
        if i: s += f'<line x1="690" y1="{y}" x2="1150" y2="{y}" stroke="{BORDER}"/>'
        s += f'<circle cx="716" cy="{y+33}" r="5" fill="{col}"/>'
        if i == 0: s += f'<circle cx="716" cy="{y+33}" r="5" fill="none" stroke="{col}"><animate attributeName="r" values="5;12" dur="2s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="2s" repeatCount="indefinite"/></circle>'
        s += f'<text x="736" y="{y+30}" fill="{FG}" font-family="{SANS}" font-size="16" font-weight="600">{t}</text><text x="736" y="{y+49}" fill="{DIM}" font-family="{MONO}" font-size="11">{sub}</text>'
        p, w = pill(0, 0, tag, size=11); s += f'<g transform="translate({1130-w:.0f} {y+20})">{p}</g>'
    return frame(s, "WHAT I'M BUILDING")

def orbit():    # Magic UI "Orbiting Circles": nodes ride circular paths and stay upright
    cx, cy = 940, 150
    s = f'<g fill="none" stroke="{BORDER}"><circle cx="{cx}" cy="{cy}" r="62"/><circle cx="{cx}" cy="{cy}" r="118" stroke-dasharray="2 6"/></g>'
    s += f'<circle cx="{cx}" cy="{cy}" r="30" fill="{PANEL}" stroke="{BORDER}"/><text x="{cx}" y="{cy+5}" text-anchor="middle" fill="{FG}" font-family="{MONO}" font-size="14" font-weight="700">REX</text>'
    def ring(r, items, dur, rev):
        path = f"M{cx+r} {cy}A{r} {r} 0 1 {0 if rev else 1} {cx-r} {cy}A{r} {r} 0 1 {0 if rev else 1} {cx+r} {cy}"
        out = ''
        for i, (t, col) in enumerate(items):
            p, w = pill(-(len(t) * 11 * 0.62 + 20) / 2, -13, t, col, FG, 11)
            out += f'<g>{p}<animateMotion dur="{dur}s" begin="-{dur * i / len(items):.2f}s" repeatCount="indefinite" path="{path}"/></g>'
        return out
    s += ring(62, [("Claude", ORANGE), ("AWS", BLUE), ("Postgres", BORDER)], 28, False)
    s += ring(118, [("HIPAA", GREEN), ("Bedrock", BORDER), ("MCP", BORDER), ("IAM", BORDER), ("agents", BORDER)], 48, True)
    return frame(s, "SECURITY · AWS · AI")

def marquee():  # Magic UI "Marquee": rows of tags drift, edges fade out
    rows = [["AWS", "EC2", "S3", "SES", "Bedrock", "IAM", "CloudTrail"], ["HIPAA", "BAAs", "least privilege", "audit trails", "row-level security"], ["Claude", "AI agents", "MCP servers", "TypeScript", "React", "Postgres", "Python"]]
    s = f'''<defs><linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".15" stop-color="#fff"/><stop offset=".85" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect x="680" y="40" width="480" height="220" fill="url(#fade)"/></mask><clipPath id="c"><rect x="680" y="40" width="480" height="220"/></clipPath></defs><g mask="url(#m)" clip-path="url(#c)">'''
    for i, row in enumerate(rows):
        x, items = 0, ''
        for rep in range(2):
            for t in row:
                p, w = pill(x, 0, t, BORDER, MUTED if rep or True else FG); items += p; x += w + 10
        half = x / 2; y = 80 + i * 52
        a, b = (0, -half) if i % 2 == 0 else (-half, 0)
        s += f'<g transform="translate(680 {y})"><g>{items}<animateTransform attributeName="transform" type="translate" from="{a:.0f} 0" to="{b:.0f} 0" dur="{22 + i*6}s" repeatCount="indefinite"/></g></g>'
    return frame(s + '</g>', "WHAT I WORK WITH")

def alist():    # Magic UI "Animated List": events stack in one by one, then the loop restarts
    ev = [("Deploy passed", "clinic portal · AWS", GREEN), ("Backup restore test passed", "nightly · S3", GREEN), ("Agent report sent", "8:00 AM · reviewed by a human", BLUE), ("Motion in Hall", "Home Radar · WiFi", ORANGE)]
    s, n, D = '', len(ev), 12
    for i, (t, sub, col) in enumerate(ev):
        y = 44 + (n - 1 - i) * 54   # newest on top
        k0 = 0.06 + i * 0.16
        s += f'''<g opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{k0:.2f};{k0+.04:.2f};.94;1" dur="{D}s" repeatCount="indefinite"/>
<animateTransform attributeName="transform" type="translate" values="0 -12;0 -12;0 0;0 0" keyTimes="0;{k0:.2f};{k0+.04:.2f};1" dur="{D}s" repeatCount="indefinite"/>
<rect x="720" y="{y}" width="420" height="46" rx="10" fill="{PANEL}" stroke="{BORDER}"/><circle cx="744" cy="{y+23}" r="9" fill="{col}" opacity=".18"/><circle cx="744" cy="{y+23}" r="4" fill="{col}"/>
<text x="764" y="{y+20}" fill="{FG}" font-family="{SANS}" font-size="14" font-weight="600">{t}</text><text x="764" y="{y+36}" fill="{DIM}" font-family="{MONO}" font-size="11">{sub}</text>
<text x="1124" y="{y+20}" text-anchor="end" fill="{DIM}" font-family="{MONO}" font-size="11">{["now", "2m", "8m", "1h"][n-1-i]}</text></g>'''
    return frame(s, "WHAT RUNS WHILE I SLEEP")

if len(sys.argv) > 3 and sys.argv[3] == "round2":
    for name, fn in (("status", status), ("orbit", orbit), ("marquee", marquee), ("alist", alist)):
        open(f"explore/banner-{name}.svg", "w").write(fn())
    print("round2 ok")

# ---- chosen: the marquee banner, in both themes, written to assets/
LIGHT = {BG: "#ffffff", BORDER: "#d0d7de", FG: "#1f2328", DIM: "#656d76", MUTED: "#59636e", LINE: "#eaeef2", PANEL: "#f6f8fa"}
if len(sys.argv) > 3 and sys.argv[3] == "assets":
    dark = marquee()
    light = dark
    for d, l in LIGHT.items(): light = light.replace(f'"{d}"', f'"{l}"')
    open("assets/banner-dark.svg", "w").write(dark); open("assets/banner-light.svg", "w").write(light)
    print("assets ok")
