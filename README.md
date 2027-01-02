<p align="center"><a href="https://taza.ae/research/studies/dubai-metro-station-shares/?utm_source=github&utm_medium=referral&utm_campaign=dubai-metro-station-shares&utm_content=cover"><img src="cover.jpg" alt="EXPO 2020 lost the most share across the two full years. It gained the most when the comparison starts in April." width="100%"></a></p>

# The Dubai Metro station that changes the ranking

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669074.svg)](https://doi.org/10.5281/zenodo.25669074) &nbsp; **2022 and 2025** · [Read the study on Taza](https://taza.ae/research/studies/dubai-metro-station-shares/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/dubai-metro-station-shares/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-metro-station-shares) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

In March 2022, **EXPO 2020 topped the Dubai Metro station table**. That single month’s count of 2.28 million was bigger than the station’s estimated count for the whole of 2025. Yet compare April with April, May with May and so on through December, and 2025 wins every time.

Which station lost the most ground between 2022 and 2025? By share of the annual total, EXPO 2020. Which gained the most if we compare the last nine months of each year? **Also EXPO 2020.**

We followed the same 53 stations across the two years. The five leaders together took **23.38% in 2022 and 23.06% in 2025**. Behind that small shift are a change at number five, a near tie at number ten and one station that accounts for more than a third of all the changes in order.

[Compare all 53 stations](analysis/stations.csv) · [See which stations traded places](analysis/reversals.csv) · [Test 28 time windows](analysis/windows.csv) · [Monthly counts](analysis/monthly.csv)

> These shares describe the Roads and Transport Authority’s station file. Its 2025 total of 386.4 million exceeds [RTA’s published 294.7 million metro riders](https://www.mediaoffice.ae/en/news/2026/february/15-02/rta-records-802-riders-in-dubai-2025). The difference varies by station. A 6% share here cannot tell us that 6% of passengers used a station. The 2025 station figures are estimates.

## The month that outweighed a year

![EXPO 2020 monthly station counts in 2022 and 2025. March 2022 alone exceeded the full 2025 estimate. In every month from April to December, the 2025 estimate was higher.](analysis/expo.svg)

Three months supplied **86%** of EXPO 2020’s 2022 count. In March it stood ahead of BurJuman by 666,404. By April it ranked 50th. A reader looking up the annual ranking would find it in 27th place and miss both extremes.

| EXPO 2020 | 2022 count | 2025 estimate | Rank in 2022 → 2025 | Share in 2022 → 2025 |
|---|---:|---:|---:|---:|
| January–March | 3,970,673 | 462,109 | 2 → 50 | 5.30% → 0.49% |
| April–December | 643,681 | 1,558,826 | 50 → 49 | 0.29% → 0.53% |
| Full year | 4,614,354 | 2,020,935 | 27 → 50 | 1.56% → 0.52% |

Across April–December, EXPO 2020 gained 0.242 percentage points, narrowly ahead of Al Garhoud at 0.233. The 142% increase in EXPO 2020’s count lifted it just **one place**. It started from a small base and all 52 other stations also grew over those months. The two comparisons answer different questions. Keep January–March to describe each full year. Use the shorter comparison to see how heavily the full-year result depends on that first quarter.

## Business Bay joins the top five while losing share

The count for Business Bay rose by 3.31 million. It passed Mall of the Emirates, where the increase was 1.64 million. Across the file, however, the total grew by 31.0%. Business Bay grew by 28.7%, enough to move up the table and still account for a smaller slice of the total.

| Station, in 2025 order | Rank in 2022 → 2025 | Count growth | 2022 share | 2025 share | Change in points |
|---|---:|---:|---:|---:|---:|
| BurJuman | 1 → 1 | +36.3% | 6.00% | 6.24% | +0.24 |
| Union | 3 → 2 | +28.2% | 4.52% | 4.42% | −0.10 |
| Burj Khalifa/Dubai Mall | 2 → 3 | +23.1% | 4.62% | 4.34% | −0.28 |
| Al Rigga | 5 → 4 | +39.5% | 3.95% | 4.21% | +0.26 |
| Business Bay | 6 → 5 | +28.7% | 3.91% | 3.84% | −0.07 |
| Mall of the Emirates | 4 → 6 | +13.0% | 4.28% | 3.69% | −0.59 |
| Sharaf DG | 10 → 7 | +39.4% | 3.30% | 3.51% | +0.21 |
| City Centre Deira | 7 → 8 | +23.1% | 3.72% | 3.50% | −0.22 |
| DMCC | 8 → 9 | +18.9% | 3.56% | 3.23% | −0.33 |
| Dubai Internet City | 11 → 10 | +29.9% | 3.20% | 3.17% | −0.03 |
| ADCB | 12 → 11 | +33.4% | 3.12% | 3.17% | +0.06 |
| Baniyas Square | 9 → 12 | +15.7% | 3.44% | 3.04% | −0.40 |

Only one station recorded a lower annual count. **Eighteen lost share.** Al Rigga gained the most share across the full year, just ahead of BurJuman. Both started in the top five.

## How much did the leaders keep?

A league table replaces a station as soon as it drops out. To see what happened to the places that led in 2022, we also held their names fixed. The original five went from 23.38% to 22.91%. Bringing Business Bay into the group adds back 0.15 points.

| Group | 2022 | 2025, original stations | 2025, ranked again |
|---|---:|---:|---:|
| First | 6.00% | 6.24% | 6.24% |
| First 3 | 15.15% | 15.01% | 15.01% |
| First 5 | 23.38% | 22.91% | 23.06% |
| First 10 | 41.31% | 40.03% | 40.16% |
| First 15 | 55.39% | 53.68% | 53.69% |
| First 20 | 66.07% | 64.89% | 64.89% |

BurJuman increased its lead while the group of 15 lost 1.71 points. Both can happen as growth spreads across the rest of the table. For instance, Al Garhoud climbed from 33rd to 29th and added almost as much share as BurJuman.

## Which rankings survive a missing month?

There are 1,378 ways to choose two of the 53 stations. In **63 pairs** the station ahead in 2022 was behind in 2025. EXPO 2020 features in 23 of those pairs. In the April–December comparison, only one of 42 switches involves EXPO 2020.

We then dropped January from both years, put it back, dropped February and repeated the exercise through December. Two adjacent places in a ranking can deserve quite different levels of confidence.

- **Fifth place holds up.** Business Bay finishes fifth in every one of the 12 shorter 2025 tables. Its annual lead over Mall of the Emirates was 577,872.
- **Tenth place is fragile.** Dubai Internet City led ADCB by 7,022 on counts of over 12 million each. Both round to 3.17%. Dropping January, February, April, September, October or November gives tenth place to ADCB.
- **The top five lose share in all 12 tests.** The drop ranges from 0.25 to 0.45 percentage points. Restricting both years to the six months with at least 28 observed days in 2025 gives 23.35% in 2022 and 23.03% in 2025.

These checks show how rankings depend on which months are included. They cannot recover missing days or measure the uncertainty of the estimates.

## Method

The [Dubai Data portal](https://data.dubai/) publishes RTA’s `metro_passengers_trips_by_station_monthly`. We used [Taza’s cleaned station series and audit notes](https://github.com/taza-ae/dubai-metro/blob/7856d340a9abf5c7b5188ab73618f44fd93349c8/ridership/NOTES.md). All 53 metro stations have 12 usable months in 2022 and 2025. The intervening years have gaps. Tram stops are outside the comparison. Stable IDs follow stations across name changes. Union and BurJuman each count once across lines.

The 2022 file has monthly totals. In 2025 the upstream series scales each station’s daily average to the length of the month, using 24–29 observed days per month and 325 in all. Unobserved days could have had a different mix of travel. A station sum also exceeds [RTA’s 2022 ridership figure](https://www.mediaoffice.ae/en/news/2023/february/26-02/rta), 294.9 million against 225.1 million. We retain the station file’s own denominator in each period. These records cannot settle questions about peak-hour crowding, transfers or the number of distinct travellers.

For each window we add the monthly counts before ranking, divide by all 53 stations’ combined count for that window and round only for display. A change in points subtracts the earlier percentage from the later one. [Rebuild the comparisons and check the source extract](analysis/README.md).

## بالعربية

<p dir="rtl" lang="ar">تصدّرت محطة إكسبو ٢٠٢٠ محطات مترو دبي في مارس ٢٠٢٢، إذ بلغ العدد المسجّل فيها خلال ذلك الشهر وحده ٢٫٢٨ مليون، متجاوزاً التقدير لعام ٢٠٢٥ بأكمله. وعند مقارنة الفترة من أبريل إلى ديسمبر في العامين، ارتفع العدد في المحطة من نحو ٦٤٤ ألفاً إلى ١٫٥٦ مليون. وسجّلت المحطة أكبر زيادة في حصتها خلال تلك الفترة، رغم أنها شهدت أكبر تراجع في الحصة عند مقارنة العامين كاملين.</p>

<p dir="rtl" lang="ar">انخفضت حصة المحطات الخمس الأولى من ٢٣٫٣٨٪ إلى ٢٣٫٠٦٪ من إجمالي الأعداد المسجّلة في ٥٣ محطة. وحلّت محطة الخليج التجاري في المركز الخامس. تختلف أرقام ملف المحطات عن إجمالي عدد الركاب الذي تعلنه هيئة الطرق والمواصلات، وتستند تقديرات عام ٢٠٢٥ إلى بيانات أيام الرصد المتاحة في كل شهر.</p>

## The figures in brief

The five busiest stations accounted for 23.06% of Dubai Metro station counts in 2025, close to their combined 23.38% share in 2022.

BurJuman led both years. Union moved from third to second and Business Bay joined the top five in 2025. The first five stations are selected independently each year from the same 53-station panel.

![Where metro counts concentrate. Share of 53 Dubai Metro stations’ estimated counts in 2025, %](chart.png)


### How close was tenth place?

Dubai Internet City led ADCB by 7,022 in the full 2025 station estimates. Drop September alone and ADCB takes tenth place by just 673. Omit August instead and Dubai Internet City leads by 113,364. The two stations occupy tenth and eleventh place in all 12 comparisons.

![How close was tenth place?](analysis/extra/chart.svg)

## Try it with your own selection

**[Test the station rankings](https://taza-ae-dubai-data-desk.static.hf.space/dubai-metro-station-shares/explore.html)**. Start with EXPO 2020 and switch from the full year to April through December. Each window compares like months in the two years. The explorer lets you copy a link to that selection or download its table. To work offline, save [explore.html](explore.html) and [cover.jpg](cover.jpg) in one directory.

## Questions readers ask

**Why can a station gain trips and lose share?**

If the rest of the network grows faster, a station can have a larger count and a smaller fraction at the same time. Look at the panel total in each window.

**Could a trip appear more than once?**

The public station file does not identify travellers or link trips. The sum differs from the separate network total. Use the station comparison for ranks and shares only.

## What is in this release

[Main CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field guide](DATA-DICTIONARY.md) · [Table schemas](datapackage.json)

- [monthly](analysis/monthly.csv) · 1,272 rows
- [reversals](analysis/reversals.csv) · 1,775 rows
- [stations](analysis/stations.csv) · 1,484 rows
- [windows](analysis/windows.csv) · 28 rows

[Detailed methods](analysis/README.md) · [Versioned inputs](sources.json) · [Run a focused calculation](study.ipynb) · [What changed](CHANGELOG.md)

### Reproduce the figures

Retain the 53 metro stations with twelve usable months in both 2022 and 2025. Exclude tram stops and the incomplete years 2023 and 2024. The 2025 inputs include monthly estimates scaled from observed days. For each year sort annual counts in descending order and divide by that year’s panel sum. Cumulative shares use the unrounded counts. A station ID follows the station through name changes.

[Dubai Data portal](https://data.dubai/), RTA metro_passengers_trips_by_station_monthly, via [Taza’s station series](https://github.com/taza-ae/dubai-metro/tree/main/ridership). [RTA’s reported 2025 total](https://www.mediaoffice.ae/en/news/2026/february/15-02/rta-records-802-riders-in-dubai-2025).

The estimated 2025 station sum is 386.4 million versus RTA’s 294.7 million riders. These measures differ. Use the shares only within the station file. They cannot measure distinct riders, crowding or the probability of finding a seat.

Run from the project directory with Python 3.9 or later. See [METHOD.md](METHOD.md) for inputs and the offline procedure.

```sh
python3 build.py --check
python3 analysis/rebuild.py --check
python3 analysis/extra/plot.py --check
```

## For editors

**EXPO 2020 lost the most share across the two full years. It gained the most when the comparison starts in April.** This finding covers 2022 and 2025. Keep the sample definition and the time period with any extract.

[Print PNG](chart.png) · [Editable chart](chart.svg) · [Expo](analysis/expo.svg) · [Chart](analysis/extra/chart.svg) · [Cover](cover.jpg) · [Newsroom kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-metro-station-shares/dubai-metro-station-shares.zip)

Taza’s published analysis and artwork use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code uses [MIT](LICENSE). The tables use **Dubai Open Data Licence**. See [original provider credits and rights](NOTICE.md) and indicate changes.

Suggested source line

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-metro-station-shares/), [The Dubai Metro station that changes the ranking](https://doi.org/10.5281/zenodo.25669074), 2022 and 2025. Data from Roads and Transport Authority, Dubai · station series.

To embed the graphic with a source link, paste this into your page or host [the HTML file](embed.html).

```html
<iframe src="https://taza.ae/research/desk/dubai-metro-station-shares/embed.html" title="Where Dubai Metro station counts concentrate" width="100%" height="680" style="border:0" loading="lazy" referrerpolicy="no-referrer"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-metro-station-shares/">Taza Research (taza.ae)</a> · The Dubai Metro station that changes the ranking<br>Data from Roads and Transport Authority, Dubai · station series.</p>
```

## For data users

[Story metadata](story.json) includes source, period, units through the schema, caveats, credit and reuse terms. [tables.json](tables.json) lists additional files with checksums. Link readers to the study when displaying a number.

```python
import json
from urllib.request import urlopen

study = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/dubai-metro-station-shares/main/story.json"))
rows = json.load(urlopen(study["json"]))
assert len(rows) == study["rows"]
print(study["credit"], "https://taza.ae/research/studies/dubai-metro-station-shares/")
print(study["limitations"], rows[0])
```

## About Taza

[Taza](https://taza.ae/) publishes a free map of Dubai homes and open research on the city. Browse [all studies and interactive tools](https://taza-ae-dubai-data-desk.static.hf.space/) or read [the data catalog](https://taza-ae-dubai-data-desk.static.hf.space/catalog.json).

[Where half of Dubai lives, down to the last 966 residents](https://github.com/taza-ae/dubai-population-concentration) · [The UAE petrol bill that depends on when you drive](https://github.com/taza-ae/uae-fuel-tank-cost)
