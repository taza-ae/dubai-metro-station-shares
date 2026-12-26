"""Run with Python 3.9+ to draw chart.svg, or with --check to verify it."""
import argparse
import csv
from html import escape
from pathlib import Path

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
parser.add_argument("--input", type=Path, default=here.parent / "monthly.csv")
args = parser.parse_args()
with args.input.open(encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

ink, muted, teal, clay, pale = "#132f3a", "#465e68", "#006d68", "#bb461e", "#cbd8d8"
svg = []


def text(x, y, value, size=20, color=ink, anchor="start", weight=400):
    svg.append(f'<text x="{x:.2f}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>')


def rect(x, y, w, h, fill):
    assert w >= 0 and h >= 0 and x >= 0 and x + w <= 1040
    svg.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h}" fill="{fill}"/>')


def begin(height, tag, title, sub):
    svg.extend([f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{height}" viewBox="0 0 1040 {height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(sub)}</desc>',
                '<rect width="100%" height="100%" fill="#fcfaf5"/>',
                '<g font-family="Arial, Helvetica, sans-serif">'])
    text(44, 43, tag, 17, teal, weight=700)
    text(44, 95, title, 37, weight=700)
    text(44, 133, sub, 21, muted)


def finish(height, credit):
    rect(44, height - 57, 952, 1, pale)
    text(44, height - 25, credit, 17, muted)
    text(996, height - 25, "taza.ae", 19, teal, "end", 700)
    svg.append("</g></svg>")
    result = ("\n".join(svg) + "\n").encode()
    chart = here / "chart.svg"
    if args.check:
        if result != chart.read_bytes():
            raise ValueError("Chart differs")
    else:
        chart.write_bytes(result)


def margin(omitted):
    totals = {}
    for r in rows:
        if r["month"][:4] == "2025" and int(r["month"][-2:]) != omitted:
            k = r["station_id"]
            totals[k] = totals.get(k, 0) + int(r["count"])
    a, b = "dubai-internet-city", "adcb"
    assert len(totals) == 53 and set(sorted(totals, key=totals.get, reverse=True)[9:11]) == {a, b}
    return totals[a] - totals[b]


gaps = [margin(m) for m in range(13)]
assert gaps[0] == 7022 and sum(n < 0 for n in gaps) == 6
begin(840, "DUBAI METRO     /     2025 ESTIMATES", "Six ways to change who ranks tenth",
      "The lead in estimated station counts after removing one month at a time from 2025.")
text(44, 193, "Month omitted", 19, ink, weight=700)
text(525, 193, "ADCB leads", 21, clay, "end", 700)
text(580, 193, "Dubai Internet City leads", 21, teal, weight=700)
rect(44, 209, 952, 41, "#e5eeec")
rect(552, 207, 1, 548, muted)
months = "None January February March April May June July August September October November December".split()
for i, (name, gap) in enumerate(zip(months, gaps)):
    y = 230 + i * 42
    text(44, y+7, name, weight=700 if i == 0 else 400)
    x = 552 + gap * .003
    color = teal if gap > 0 else clay
    rect(min(x, 552), y-11, abs(gap)*.003, 22, color)
    text(x + (10 if gap > 0 else -10), y+7, f"{abs(gap):,}", 19, color, "start" if gap > 0 else "end", 700)
finish(840, "Taza  /  RTA station file via Dubai Data · Counts differ from passenger totals.")
