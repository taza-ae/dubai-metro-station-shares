# Table guide

Each of the 106 rows in [data.csv](data.csv) corresponds to the same object in [records.json](records.json). UTF-8, decimal point, comma separator. Empty cells represent unavailable values. Percentages are in units of 1%, so 12 means 12%. Percentage-point differences compare two rates.

| Field | Meaning |
| --- | --- |
| `year` | Calendar year |
| `station_id` | Persistent station identifier |
| `name` | Station label |
| `rank` | Descending rank |
| `fixed_stations` | Common panel size |
| `station_count` | Annual station count, including estimates |
| `panel_total` | Sum of annual station counts |
| `share_pct` | Share of panel total, % |
| `cumulative_pct` | Combined share through this rank, % |

## Supplementary files

[Definitions and denominators](analysis/README.md) · [Machine-readable inventory](tables.json)

### [monthly](analysis/monthly.csv) · 1,272 rows

`station_id`, `month`, `count`, `days_observed`

### [reversals](analysis/reversals.csv) · 1,775 rows

`window`, `leader_2022`, `leader_2025`, `margin_2022`, `margin_2025`

### [stations](analysis/stations.csv) · 1,484 rows

`window`, `station_id`, `name`, `count_2022`, `count_2025`, `growth_pct`, `rank_2022`, `rank_2025`, `share_2022_pct`, `share_2025_pct`, `change_pp`

### [windows](analysis/windows.csv) · 28 rows

`window`, `months`, `days_2025`, `total_2022`, `total_2025`, `rising_counts`, `gaining_share`, `reversals`, `involving_expo`, `largest_gain`, `largest_loss`, `top1_2022_pct`, `top1_2025_pct`, `top1_fixed_2025_pct`, `top3_2022_pct`, `top3_2025_pct`, `top3_fixed_2025_pct`, `top5_2022_pct`, `top5_2025_pct`, `top5_fixed_2025_pct`, `top10_2022_pct`, `top10_2025_pct`, `top10_fixed_2025_pct`, `top15_2022_pct`, `top15_2025_pct`, `top15_fixed_2025_pct`, `top20_2022_pct`, `top20_2025_pct`, `top20_fixed_2025_pct`, `top25_2022_pct`, `top25_2025_pct`, `top25_fixed_2025_pct`
