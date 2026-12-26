# Checking the Dubai Metro comparisons

From the repository root, run `python3 analysis/rebuild.py --check` offline with Python 3.9 or later. It reconciles all monthly sums, annual ranks and panel totals against [data.csv](../data.csv), checks the main findings and compares each generated file byte for byte. Omit `--check` to write the derived files. The root `build.py` verifies the annual source separately.

## Source and scope

The Roads and Transport Authority published the original [Dubai Data portal](https://data.dubai/) station series. Taza’s [monthly file](https://raw.githubusercontent.com/taza-ae/dubai-metro/7856d340a9abf5c7b5188ab73618f44fd93349c8/ridership/ridership_monthly.csv) and [cleaning notes](https://github.com/taza-ae/dubai-metro/blob/7856d340a9abf5c7b5188ab73618f44fd93349c8/ridership/NOTES.md) document the inputs. The [Dubai Open Data Licence](../NOTICE.md) applies to the adapted public data.

To verify the extract too, download the linked monthly file without editing it. Run `python3 analysis/rebuild.py --monthly /path/to/ridership_monthly.csv --check`. The script checks SHA-256, selects the metro rows for 2022 and 2025, verifies their quality flags and compares the four retained fields. Without `--check` it also regenerates the extract.

## Reading the tables

- [monthly.csv](monthly.csv) holds 1,272 station months. The 2022 counts are monthly totals, so the day field is empty. The 2025 estimates use the observed days shown. The same days apply to all stations in a month.
- [windows.csv](windows.csv) gives one row per comparison, with month numbers, observed days, both denominators and station counts by direction of change. A `fixed` share tracks the stations that led in the 2022 version of that window. Other shares choose leaders independently. IDs for largest changes use differences in share.
- [stations.csv](stations.csv) gives one row per window and station. Filter `window` to `year` for the headline comparison. The alternatives include a quarter, nine months, the six months with at least 28 observed days in 2025, each calendar month alone and each possible 11-month subset. `omit_03` removes March in both years. `growth_pct` divides the count change by the 2022 count. `change_pp` subtracts the 2022 share from the 2025 share.
- [reversals.csv](reversals.csv) lists each pair that strictly changes order within each window. Margins are positive differences in counts. Equal counts do not count as reversals. Ranks break ties by ID. Windows overlap, so never sum rows across windows.

The [graphic](expo.svg) uses the monthly counts. Totals cover station records and differ from published ridership. No result estimates unique riders.
