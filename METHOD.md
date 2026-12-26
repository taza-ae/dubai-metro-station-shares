# The Dubai Metro station that changes the ranking

2022 and 2025 · Taza

## Main sample

Retain the 53 metro stations with twelve usable months in both 2022 and 2025. Exclude tram stops and the incomplete years 2023 and 2024. The 2025 inputs include monthly estimates scaled from observed days. For each year sort annual counts in descending order and divide by that year’s panel sum. Cumulative shares use the unrounded counts. A station ID follows the station through name changes.

[Dubai Data portal](https://data.dubai/), RTA metro_passengers_trips_by_station_monthly, via [Taza’s station series](https://github.com/taza-ae/dubai-metro/tree/main/ridership). [RTA’s reported 2025 total](https://www.mediaoffice.ae/en/news/2026/february/15-02/rta-records-802-riders-in-dubai-2025).

## Replication

From the repository root, run these commands with Python 3.9 or later and a current system time zone database. The scripts obtain only the source files they require. Instructions for local copies and supplementary tests are in [analysis/README.md](analysis/README.md).

```sh
python3 build.py --check
python3 analysis/rebuild.py --check
python3 analysis/extra/plot.py --check
```

The main build checks each input against [the pinned checksums](sources.json). Use `--inputs /path/to/parent` with `build.py` to read previously downloaded input repositories. Rebuilding from a later revision requires a new review of the selection and its coverage. The reference outputs include every row, even when the main chart shows only a subset.

## Interpretation

The estimated 2025 station sum is 386.4 million versus RTA’s 294.7 million riders. These measures differ. Use the shares only within the station file. They cannot measure distinct riders, crowding or the probability of finding a seat.

Why can a station gain trips and lose share?

If the rest of the network grows faster, a station can have a larger count and a smaller fraction at the same time. Look at the panel total in each window.

## Detailed checks

Checking the Dubai Metro comparisons · [Calculations, input files and field notes](analysis/README.md) · [Reuse conditions](NOTICE.md)
