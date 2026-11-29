# Builds assets/card-dark.svg and assets/card-light.svg: a neofetch-style spec card in GitHub's own colours.
# Live numbers come from the public contribution calendar (GITHUB_TOKEN or `gh auth token`); the
# Action in .github/workflows/card.yml re-runs this every day. Edit INFO to change the text.
import datetime as dt, json, os, subprocess, urllib.request
from xml.sax.saxutils import escape

USER = "rexxframes-prog"
INFO = [
    ("Role", "Builds secure AI systems for real businesses"),
    ("Cloud", "AWS · EC2 · S3 · SES · Bedrock · IAM · CloudTrail"),
    ("Security", "HIPAA · BAAs · least privilege · audit trails"),
    ("AI", "Claude · Bedrock · agents · MCP servers"),
    ("Shipping", "Clinic OS (private) · Home Radar (open source)"),
]
THEMES = {   # GitHub's own syntax and contribution-graph colours
    "dark":  dict(bg="#0d1117", border="#30363d", fg="#e6edf3", dim="#7d8590", lead="#30363d", key="#ffa657", val="#a5d6ff", num="#7ee787", on=["#26a641", "#39d353"], off="#161b22"),
    "light": dict(bg="#ffffff", border="#d0d7de", fg="#1f2328", dim="#656d76", lead="#d0d7de", key="#953800", val="#0a3069", num="#116329", on=["#30a14e", "#216e39"], off="#ebedf0"),
}

def calendar():
    token = os.environ.get("GITHUB_TOKEN") or subprocess.run(["gh", "auth", "token"], capture_output=True, text=True).stdout.strip()
    q = '{user(login:"%s"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}' % USER
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(),
                                 {"Authorization": f"bearer {token}", "Content-Type": "application/json"})
    cal = json.load(urllib.request.urlopen(req))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return cal["totalContributions"], [(d["date"], d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"]]

def stats(total, days):
    active = [d for d, c in days if c]
    best = run = 0
    for _, c in days: run = run + 1 if c else 0; best = max(best, run)
    cur = 0
    for i, (d, c) in enumerate(reversed(days)):
        if c: cur += 1
        elif i == 0: continue   # today may not have a commit yet
        else: break
    first = dt.date.fromisoformat(active[0])
    return [("Contributions", f"{total:,} in the last year · shipping since {first:%B %Y}"),
            ("Days shipped", f"{len(active)} · best streak {best} · current {cur}")]

W, FS, LH, X0, Y0 = 1200, 19, 30, 56, 62
CW = FS * 0.602            # monospace advance width
VX = X0 + round(17 * CW)   # where values start, after the dotted leader
def card(t, rows):
    c = THEMES[t]
    lines = INFO + [None] + rows
    H = Y0 + LH * (len(lines) + 1) + 14
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Alejandro Rey, Rex Frames: builds secure AI systems for real businesses on AWS. {escape(rows[0][1])}.">',
         f'<style>text{{font-family:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace;font-size:{FS}px;white-space:pre}}</style>',
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{c["bg"]}" stroke="{c["border"]}"/>']
    o.append(f'<text x="{X0}" y="{Y0}" fill="{c["fg"]}"><tspan fill="{c["key"]}">alejandro</tspan>@<tspan fill="{c["key"]}">rexframes</tspan></text>')
    o.append(f'<text x="{X0}" y="{Y0 + LH}" fill="{c["lead"]}">{"─" * 19}</text>')
    y = Y0 + LH * 2
    for ln in lines:
        if ln:
            k, v = ln
            dots = " " + "." * max(2, int((VX - X0) / CW) - len(k) - 2) + " "
            col = c["num"] if ln in rows else c["val"]
            o.append(f'<text x="{X0}" y="{y}"><tspan fill="{c["key"]}">{escape(k)}</tspan><tspan fill="{c["lead"]}">{dots}</tspan><tspan x="{VX}" fill="{col}">{escape(v)}</tspan></text>')
        y += LH
    o.append('</svg>')
    return "\n".join(o)

if __name__ == "__main__":
    rows = stats(*calendar())
    assert rows[0][1][0].isdigit(), rows
    for t in THEMES:
        open(f"assets/card-{t}.svg", "w").write(card(t, rows))
    print(rows)
