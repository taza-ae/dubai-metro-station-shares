"""Rebuild the supplementary tables and graphic from the local release files."""
import argparse
import csv
import hashlib
import io
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--data", type=Path, default=HERE.parent / "data.csv")
parser.add_argument("--check", action="store_true", help="Compare files without writing")
parser.add_argument("--monthly", type=Path, help="Optional full Taza monthly station file for source verification")
args = parser.parse_args()
with args.data.open(encoding="utf-8", newline="") as stream:
    rows = list(csv.DictReader(stream))


def save(filename, content):
    path = HERE / filename
    if args.check:
        if path.read_bytes() != content.encode():
            raise ValueError(f"Mismatch in {filename}")
    else:
        path.write_bytes(content.encode())


def table(filename, data):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(data[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(data)
    save(filename, buf.getvalue())


def require(condition, message):
    if not condition:
        raise ValueError(message)


ink, muted, line, teal, clay = "#132f3a", "#465e68", "#d7dede", "#006d68", "#bb461e"
art = []


def start(title, description, height=640):
    art.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{height}" viewBox="0 0 1040 {height}" role="img" aria-labelledby="title description">')
    art.append(f'<title id="title">{escape(title)}</title><desc id="description">{escape(description)}</desc>')
    art.append('<rect width="100%" height="100%" fill="#fcfaf5"/>')
    art.append('<g font-family="Arial, Helvetica, sans-serif">')


def label(x, y, text, size=18, color=ink, weight=400, anchor="start"):
    art.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(text))}</text>')


def rect(x, y, width, height, color):
    art.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{width:.2f}" height="{height:.2f}" fill="{color}"/>')


def finish(filename):
    art.append('</g></svg>')
    save(filename, "\n".join(art) + "\n")
    print("Checked" if args.check else "Built", filename, "and supporting tables")


# Use the small local extract by default. Verify it against the original on request.
from itertools import combinations

years = (2022, 2025)
months = tuple(range(1, 13))
expo = "expo-2020"
if args.monthly:
    raw = args.monthly.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == "8347f0378c6669220ce9cc0f227e6931f34b0e51ba268e887dff2236b97b825a",
            "Unexpected monthly source revision")
    extract = []
    for r in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))):
        if r["mode"] != "metro" or int(r["month"][:4]) not in years:
            continue
        require(r["quality"] == ("ok" if r["month"][:4] == "2022" else "estimated"), "Check quality flags")
        extract.append(dict(station_id=r["station_id"], month=r["month"], count=int(float(r["trips"])),
                            days_observed=int(float(r["days_observed"])) if r["days_observed"] else ""))
    table("monthly.csv", extract)

with (HERE / "monthly.csv").open(encoding="utf-8") as f:
    monthly = list(csv.DictReader(f))
annual = {(int(r["year"]), r["station_id"]): r for r in rows}
names = {r["station_id"]: r["name"] for r in rows}
ids = sorted(names)
count = {(int(r["month"][:4]), int(r["month"][5:]), r["station_id"]): int(r["count"]) for r in monthly}
require(len(ids) == 53 and len(rows) == len(annual) == 106 and len(count) == len(monthly) == 1272,
        "Expected 53 stations in two complete years")
days = {}
for r in monthly:
    if r["month"].startswith("2025"):
        m, n = int(r["month"][5:]), int(r["days_observed"])
        require(days.setdefault(m, n) == n, "Uneven station coverage")
for y in years:
    for s in ids:
        require(sum(count[y, m, s] for m in months) == int(annual[y, s]["station_count"]), "Annual mismatch")

windows = {"year": months, "jan_mar": months[:3], "apr_dec": months[3:],
           "at_least_28_days": tuple(m for m in months if days[m] >= 28)}
windows.update({f"month_{m:02}": (m,) for m in months})
windows.update({f"omit_{m:02}": tuple(n for n in months if m != n) for m in months})
stations, reversals, panels = [], [], []
for key, subset in windows.items():
    totals = {y: {s: sum(count[y, m, s] for m in subset) for s in ids} for y in years}
    total = {y: sum(totals[y].values()) for y in years}
    order = {y: sorted(ids, key=lambda s: (-totals[y][s], s)) for y in years}
    ranks = {y: {s: i for i, s in enumerate(order[y], 1)} for y in years}
    if key == "year":
        require(all(ranks[y][s] == int(annual[y, s]["rank"]) and total[y] == int(annual[y, s]["panel_total"])
                    for y in years for s in ids), "Annual rank or denominator mismatch")
    a, b = years
    shares = {y: {s: 100 * totals[y][s] / total[y] for s in ids} for y in years}
    changes = {s: shares[b][s] - shares[a][s] for s in ids}
    for s in order[a]:
        stations.append(dict(window=key, station_id=s, name=names[s], count_2022=totals[a][s], count_2025=totals[b][s],
                             growth_pct=round(100 * (totals[b][s] / totals[a][s] - 1), 6),
                             rank_2022=ranks[a][s], rank_2025=ranks[b][s],
                             share_2022_pct=round(shares[a][s], 6), share_2025_pct=round(shares[b][s], 6),
                             change_pp=round(changes[s], 6)))
    flipped = [(s, t) for s, t in combinations(order[a], 2)
               if totals[a][s] > totals[a][t] and totals[b][s] < totals[b][t]]
    for s, t in flipped:
        reversals.append(dict(window=key, leader_2022=s, leader_2025=t,
                              margin_2022=totals[a][s] - totals[a][t], margin_2025=totals[b][t] - totals[b][s]))
    panel = dict(window=key, months=" ".join(map(str, subset)), days_2025=sum(days[m] for m in subset),
                 total_2022=total[a], total_2025=total[b], rising_counts=sum(totals[b][s] > totals[a][s] for s in ids),
                 gaining_share=sum(changes[s] > 0 for s in ids), reversals=len(flipped),
                 involving_expo=sum(expo in pair for pair in flipped),
                 largest_gain=max(changes, key=changes.get), largest_loss=min(changes, key=changes.get))
    for k in (1, 3, 5, 10, 15, 20, 25):
        for y in years:
            panel[f"top{k}_{y}_pct"] = round(sum(shares[y][s] for s in order[y][:k]), 6)
        panel[f"top{k}_fixed_2025_pct"] = round(sum(shares[b][s] for s in order[a][:k]), 6)
    panels.append(panel)

require(panels[0]["reversals"] == 63 and panels[0]["involving_expo"] == 23
        and panels[0]["largest_loss"] == panels[2]["largest_gain"] == expo, "Check the findings")
table("windows.csv", panels)
table("stations.csv", stations)
table("reversals.csv", reversals)

start("One extraordinary quarter at EXPO 2020",
      "Monthly counts at EXPO 2020 station peaked in March 2022. Every April to December count in 2025 exceeded the same month in 2022.")
label(46, 45, "DUBAI METRO     /     EXPO 2020 STATION", 17, teal, 700)
label(46, 94, "One quarter supplied 86% of the 2022 count", 36, ink, 700)
label(46, 132, "Monthly station counts in millions", 20, muted)
for x, color, key in [(635, clay, "2022"), (754, teal, "2025 estimate")]:
    rect(x, 115, 18, 18, color)
    label(x + 27, 131, key, 19, color, 700)
for i in range(6):
    y = 475 - i * 60
    rect(97, y, 904, 1, line)
    label(80, y + 6, f"{i/2:.1f}", 17, muted, anchor="end")
for m, mon in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1):
    x = 133 + (m - 1) * 75
    label(x, 507, mon, 18, ink, 700, "middle")
    for year, offset, color in [(2022, -24, clay), (2025, 1, teal)]:
        value = count[year, m, expo] / 1e6
        rect(x + offset, 475 - 120 * value, 23, 120 * value, color)
        if year == 2022 and m <= 3:
            label(x - 12, 465 - 120 * value, f"{value:.2f}", 18, color, 700, "middle")
rect(321, 168, 1.5, 312, "#98a5a8")
rect(338, 210, 470, 122, "#fcfaf5")
label(354, 241, "April to December", 24, ink, 700)
label(354, 279, "2025 exceeds 2022 in all nine months.", 22, teal)
label(354, 313, "The total rises from 643,681 to 1,558,826.", 21)
rect(46, 541, 948, 1, line)
label(46, 576, "RTA station series via Taza  /  Monthly estimates in 2025 use 24–29 observed days.", 17, muted)
label(46, 607, "These counts differ from RTA’s published ridership totals.", 17, muted)
finish("expo.svg")
