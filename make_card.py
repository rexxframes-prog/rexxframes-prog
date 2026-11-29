# Builds assets/card-dark.svg and assets/card-light.svg: a neofetch-style spec card in GitHub's own code colours.
# Edit LINES and re-run; both themes stay in sync.
from xml.sax.saxutils import escape
GLYPHS = {   # 5x7 pixel letters, drawn as contribution-graph squares
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
}
LINES = [
    ("Role", "Builds secure AI systems for real businesses"),
    ("Company", "Rex Frames"),
    ("Cloud", "AWS · EC2 · S3 · SES · SNS · Bedrock · IAM · CloudTrail"),
    ("Security", "HIPAA · BAAs · least privilege · audit trails"),
    ("AI", "Claude · Bedrock · agents · MCP servers"),
    ("Stack", "TypeScript · React · Postgres · Python · Swift"),
    ("Shipping", "Clinic OS (private) · Home Radar (open source)"),
    ("Teaching", "Claude From Zero"),
    ("Rule", "Code first, AI second"),
    None,
    ("Contributions", "5,018 this year · 185 days shipped"),
]
THEMES = {   # GitHub's own syntax-highlighting colours
    "dark":  dict(bg="#0d1117", border="#30363d", fg="#e6edf3", dim="#7d8590", key="#ffa657", val="#a5d6ff", art=["#0e4429", "#006d32", "#26a641", "#39d353"], off="#161b22"),
    "light": dict(bg="#ffffff", border="#d0d7de", fg="#1f2328", dim="#656d76", key="#953800", val="#0a3069", art=["#9be9a8", "#40c463", "#30a14e", "#216e39"], off="#ebedf0"),
}
W, LH, X0, Y0 = 960, 21, 316, 46
H = Y0 + LH * (len(LINES) + 2) + 6
def card(t):
    c = THEMES[t]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Alejandro Rey, Rex Frames: builds secure AI systems for real businesses on AWS.">',
           f'<style>text{{font-family:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace;font-size:14px;white-space:pre}}</style>',
           f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="6" fill="{c["bg"]}" stroke="{c["border"]}"/>']
    P, C, gx, gy = 13, 11, 34, Y0 + 30   # pitch, cell size, origin: same geometry as GitHub's graph
    for li, ch in enumerate("REX"):
        for r, row in enumerate(GLYPHS[ch]):
            for k in range(6):   # 5 columns + 1 gap column between letters
                on = k < 5 and row[k] == "1"
                lvl = (r * 7 + k * 3 + li * 5) % 4   # fixed pattern, so the card never changes between builds
                x, y = gx + (li * 6 + k) * P, gy + r * P
                if li == 2 and k == 5: continue
                out.append(f'<rect x="{x}" y="{y}" width="{C}" height="{C}" rx="2" fill="{c["art"][lvl] if on else c["off"]}"/>')
    out.append(f'<text x="{gx}" y="{gy + 7 * P + 34}" fill="{c["dim"]}">rexframes.net</text>')
    out.append(f'<text x="{X0}" y="{Y0}" fill="{c["fg"]}"><tspan fill="{c["key"]}">alejandro</tspan>@<tspan fill="{c["key"]}">rexframes</tspan></text>')
    out.append(f'<text x="{X0}" y="{Y0 + LH}" fill="{c["dim"]}">{"─" * 19}</text>')
    y = Y0 + LH * 2
    for ln in LINES:
        if ln:
            k, v = ln
            out.append(f'<text x="{X0}" y="{y}"><tspan fill="{c["key"]}">{escape(k)}</tspan><tspan fill="{c["dim"]}">:</tspan><tspan x="{X0 + 128}" fill="{c["val"]}">{escape(v)}</tspan></text>')
        y += LH
    out.append('</svg>')
    return "\n".join(out)
for t in THEMES:
    open(f"assets/card-{t}.svg", "w").write(card(t))
print("ok", H)
