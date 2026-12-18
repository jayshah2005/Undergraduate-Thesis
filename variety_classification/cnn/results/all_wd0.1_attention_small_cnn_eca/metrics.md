# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.876 ± 0.006 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.941 ± 0.030 | 0.931 ± 0.043 |
| CNN + ECA, attention pool | Cab Franc | 0.842 ± 0.077 | 0.846 ± 0.072 |
| CNN + ECA, attention pool | Chardonnay | 0.958 ± 0.031 | 0.926 ± 0.051 |
| CNN + ECA, attention pool | Vidal | 0.764 ± 0.077 | 0.815 ± 0.067 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 233.4 | 1.2 | 4.4 | 9.0 |
| CNN + ECA, attention pool | Cab Franc | 4.6 | 210.4 | 2.4 | 32.6 |
| CNN + ECA, attention pool | Chardonnay | 1.8 | 4.4 | 239.6 | 4.2 |
| CNN + ECA, attention pool | Vidal | 11.2 | 34.8 | 13.0 | 191.0 |
