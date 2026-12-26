[![How much of the station count comes from the busiest five?](cover.jpg)](https://taza.ae/)

# Where Dubai Metro station counts concentrate

**The five busiest stations accounted for 23.06% of Dubai Metro station counts in 2025, close to their combined 23.38% share in 2022.**

BurJuman led both years. Union moved from third to second and Business Bay joined the top five in 2025. The first five stations are selected independently each year from the same 53-station panel.

[Download CSV](https://raw.githubusercontent.com/taza-ae/dubai-metro-station-shares/v1.0.0/data.csv) · [JSON](https://raw.githubusercontent.com/taza-ae/dubai-metro-station-shares/v1.0.0/records.json) · [Story and credit](story.json) · [Data dictionary](datapackage.json) · [Taza Data Desk](https://taza-ae-dubai-data-desk.static.hf.space/)

![Where metro counts concentrate. Share of 53 Dubai Metro stations’ estimated counts in 2025, %. The five leaders by station count. RTA reports riders separately.](chart.png)

> The estimated 2025 station sum is 386.4 million versus RTA’s 294.7 million riders. These measures differ. Use the shares only within the station file. They cannot measure distinct riders, crowding or the probability of finding a seat.

## بالعربية

<p dir="rtl" lang="ar">سجّلت أكثر خمس محطات ازدحاماً نحو ٢٣٪ من مجموع العدّ في بيانات المحطات لعام ٢٠٢٥. ويختلف هذا المجموع عن عدد ركاب المترو المعلن.</p>

## Method

**2022 and 2025 · 106 rows**

Retain the 53 metro stations with twelve usable months in both 2022 and 2025. Exclude tram stops and the incomplete years 2023 and 2024. The 2025 inputs include monthly estimates scaled from observed days. For each year sort annual counts in descending order and divide by that year’s panel sum. Cumulative shares use the unrounded counts. A station ID follows the station through name changes.

[Dubai Data portal](https://data.dubai/), RTA metro_passengers_trips_by_station_monthly, via [Taza’s station series](https://github.com/taza-ae/dubai-metro/tree/main/ridership). [RTA’s reported 2025 total](https://www.mediaoffice.ae/en/news/2026/february/15-02/rta-records-802-riders-in-dubai-2025).

### Reproduce the numbers

Run `python3 build.py --check` in the release directory with Python 3.9 or later. The script downloads the public files in [sources.json](sources.json), verifies each SHA-256 and compares both output files byte for byte. Omit `--check` to regenerate them. For an offline rebuild, use `--inputs /path/to/parent` with the named upstream repositories at the specified revisions inside that folder.

## For editors and developers

[Print PNG](chart.png) · [Editable SVG](chart.svg) · [Cover](cover.jpg) · [Live chart](https://taza-ae-dubai-data-desk.static.hf.space/dubai-metro-station-shares/embed.html) · [Standalone HTML](embed.html)

Tables and adapted public data retain the [Dubai Open Data Licence](https://data.dubai/). The download licence is on the original dataset page. Credit the original publishers and link to the source where practicable. Do not sell the original information itself. No additional licence terms apply to those data. Taza’s original text and artwork are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [credits and terms](NOTICE.md) before reuse. Please place a visible source link next to the figures.

> [Taza](https://taza.ae/) · [Where Dubai Metro station counts concentrate](https://github.com/taza-ae/dubai-metro-station-shares) · Roads and Transport Authority, Dubai · station series

Embed the chart on a site or host the single script-free HTML file yourself.

```html
<iframe src="https://taza-ae-dubai-data-desk.static.hf.space/dubai-metro-station-shares/embed.html" title="Where Dubai Metro station counts concentrate" width="100%" height="680" style="border:0" loading="lazy"></iframe>
```

For a fixed edition, read [story.json](https://raw.githubusercontent.com/taza-ae/dubai-metro-station-shares/v1.0.0/story.json) first. It includes coverage, units through the schema link, source URLs, limitations and credit. Keep those fields with the records. CSV blanks correspond to JSON null.

```python
import json
from urllib.request import urlopen

story = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/dubai-metro-station-shares/v1.0.0/story.json"))
rows = json.load(urlopen(story["json"]))
assert len(rows) == story["rows"]
print(story["credit"], story["limitations"], rows[0])
```
