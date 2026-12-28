"""Draws cards/activity.svg and cards/activity-narrow.svg from GitHub contribution data."""
import json, os, sys, urllib.request
from datetime import date
from itertools import groupby

T = dict(bg="#1c1a17", text="#f3eedf", dim="#a89f8a", accent="#ffb000", border="#5a4a22")
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
QUERY = """query($u:String!){user(login:$u){contributionsCollection{
totalPullRequestContributions totalIssueContributions
contributionCalendar{totalContributions weeks{contributionDays{date contributionCount weekday}}}}}}"""


def fetch(user):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": {"u": user}}).encode(),
        {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def summarise(data):
    c = data["data"]["user"]["contributionsCollection"]
    days = [d for w in c["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    weekday = [0] * 7
    for d in days:
        weekday[d["weekday"]] += d["contributionCount"]
    runs = [len(list(g)) for hit, g in groupby(days, lambda d: d["contributionCount"] > 0) if hit]
    return dict(
        total=c["contributionCalendar"]["totalContributions"],
        active=sum(d["contributionCount"] > 0 for d in days),
        streak=max(runs, default=0),
        best=max(days, key=lambda d: d["contributionCount"]),
        prs=c["totalPullRequestContributions"],
        issues=c["totalIssueContributions"],
        weekday=weekday,
    )


def activity(s, narrow):
    """One layout for desktop, and a stacked one with larger text for phones."""
    d = date.fromisoformat(s["best"]["date"])
    tiles = [
        (s["total"], "contributions"), (s["active"], "active days"),
        (s["streak"], "day longest streak"), (s["best"]["contributionCount"], f"on {d.day} {d:%b}, the busiest day"),
        (s["prs"], "pull request" + "s" * (s["prs"] != 1)), (s["issues"], "issue" + "s" * (s["issues"] != 1)),
    ]
    if narrow:
        tiles[3] = (tiles[3][0], f"on {d.day} {d:%b}, busiest")
        w, h, big, small, col, row, cx, cy, step, bar = 600, 700, 46, 21, 275, 100, 32, 408, 77, 56
    else:
        w, h, big, small, col, row, cx, cy, step, bar = 1140, 330, 40, 17, 290, 82, 650, 48, 65, 46
    out = f'<text x="32" y="48" font-size="{small + 2}" font-weight="700" fill="{T["accent"]}">LAST 12 MONTHS</text>'
    for i, (n, label) in enumerate(tiles):
        x, y = 32 + i % 2 * col, 112 + i // 2 * row
        out += f'<text x="{x}" y="{y}" font-size="{big}" font-weight="700" fill="{T["text"]}">{n}</text><text x="{x}" y="{y + small + 8}" font-size="{small}" fill="{T["dim"]}">{label}</text>'
    out += f'<text x="{cx}" y="{cy}" font-size="{small + 2}" font-weight="700" fill="{T["accent"]}">BY WEEKDAY</text>'
    top, base = max(max(s["weekday"]), 1), cy + 216
    for i, day in enumerate((1, 2, 3, 4, 5, 6, 0)):
        n, x = s["weekday"][day], cx + i * step
        tall = max(round(n / top * 150), 2)
        out += (
            f'<rect class="g" x="{x}" y="{base - tall}" width="{bar}" height="{tall}" rx="4" fill="{T["accent" if n == top else "border"]}" style="animation-delay:{i * 0.1:.1f}s"/>'
            f'<text x="{x + bar / 2}" y="{base - tall - 9}" text-anchor="middle" font-size="{small}" fill="{T["text"]}">{n}</text>'
            f'<text x="{x + bar / 2}" y="{base + small + 9}" text-anchor="middle" font-size="{small}" fill="{T["dim"]}">{DAYS[day]}</text>'
        )
    label = "Last 12 months: " + ", ".join(f"{n} {text}" for n, text in tiles)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t"><title id="t">{label}</title>'
        f"<style>text{{font-family:{MONO}}}.g{{transform-box:fill-box;transform-origin:bottom;animation:g .8s ease-out backwards}}@keyframes g{{from{{transform:scaleY(0)}}}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>"
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{T["bg"]}" stroke="{T["border"]}" stroke-width="2"/>{out}</svg>'
    )


def check():
    day = lambda date, n, w: dict(date=date, contributionCount=n, weekday=w)
    c = dict(totalPullRequestContributions=1, totalIssueContributions=0, contributionCalendar=dict(totalContributions=6, weeks=[
        dict(contributionDays=[day("2026-01-03", 1, 6)]), dict(contributionDays=[day("2026-01-04", 3, 0), day("2026-01-05", 0, 1), day("2026-01-06", 2, 2)])]))
    s = summarise({"data": {"user": {"contributionsCollection": c}}})
    assert (s["active"], s["streak"], s["best"]["contributionCount"], s["weekday"]) == (3, 2, 3, [3, 0, 2, 0, 0, 0, 1])


if __name__ == "__main__":
    check()
    # With a file argument, read saved data instead of calling GitHub.
    data = json.load(open(sys.argv[1], encoding="utf-8")) if len(sys.argv) > 1 else fetch(os.environ["USERNAME"])
    s = summarise(data)
    os.makedirs("cards", exist_ok=True)
    for name, narrow in (("activity", False), ("activity-narrow", True)):
        with open(f"cards/{name}.svg", "w", encoding="utf-8", newline="\n") as f:
            f.write(activity(s, narrow))
