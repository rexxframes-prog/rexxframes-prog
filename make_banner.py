# Writes assets/banner-{dark,light}.svg: the marquee banner (assets/banner-base-*.svg, edit those for design)
# plus one line of live numbers under the tagline. The Action in .github/workflows/card.yml runs this daily.
import datetime as dt, json, os, subprocess, urllib.request

USER = "rexxframes-prog"
THEMES = {"dark": dict(num="#7ee787", dim="#9198a1", sep="#30363d"), "light": dict(num="#116329", dim="#59636e", sep="#d0d7de")}

def calendar():
    token = os.environ.get("GITHUB_TOKEN") or subprocess.run(["gh", "auth", "token"], capture_output=True, text=True).stdout.strip()
    q = '{user(login:"%s"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}' % USER
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(),
                                 {"Authorization": f"bearer {token}", "Content-Type": "application/json"})
    cal = json.load(urllib.request.urlopen(req))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return cal["totalContributions"], [(d["date"], d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"]]

def numbers(total, days):
    active = [d for d, c in days if c]
    best = run = 0
    for _, c in days: run = run + 1 if c else 0; best = max(best, run)
    return [(f"{total:,}", " contributions"), (str(len(active)), " days shipped"), (str(best), " day best streak"),
            ("since ", f"{dt.date.fromisoformat(active[0]):%b %Y}")]

def line(parts, c):
    segs = []
    for i, (a, b) in enumerate(parts):
        if i: segs.append(f'<tspan fill="{c["sep"]}">  ·  </tspan>')
        segs.append(f'<tspan fill="{c["dim"]}">{a}</tspan><tspan fill="{c["num"]}">{b}</tspan>' if a == "since " else
                    f'<tspan fill="{c["num"]}">{a}</tspan><tspan fill="{c["dim"]}">{b}</tspan>')
    return ('<text x="60" y="262" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="13">'
            + "".join(segs) + "</text>")

if __name__ == "__main__":
    parts = numbers(*calendar())
    assert parts[0][0][0].isdigit(), parts
    for t, c in THEMES.items():
        base = open(f"assets/banner-base-{t}.svg").read()
        open(f"assets/banner-{t}.svg", "w").write(base.replace("</svg>", line(parts, c) + "\n</svg>"))
    print(parts)
