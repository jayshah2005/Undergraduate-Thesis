# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.870 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.969 ± 0.014 | 0.939 ± 0.024 |
| CNN + ECA, mean pool | Cab Franc | 0.801 ± 0.063 | 0.802 ± 0.047 |
| CNN + ECA, mean pool | Chardonnay | 0.970 ± 0.019 | 0.922 ± 0.058 |
| CNN + ECA, mean pool | Vidal | 0.740 ± 0.046 | 0.818 ± 0.092 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 240.2 | 0.0 | 3.2 | 4.6 |
| CNN + ECA, mean pool | Cab Franc | 1.2 | 200.2 | 14.6 | 34.0 |
| CNN + ECA, mean pool | Chardonnay | 0.4 | 2.8 | 242.4 | 4.4 |
| CNN + ECA, mean pool | Vidal | 14.2 | 47.2 | 3.6 | 185.0 |
