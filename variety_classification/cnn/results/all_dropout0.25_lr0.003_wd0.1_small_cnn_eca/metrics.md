# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.883 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.981 ± 0.010 | 0.938 ± 0.071 |
| CNN + ECA, mean pool | Cab Franc | 0.812 ± 0.054 | 0.833 ± 0.081 |
| CNN + ECA, mean pool | Chardonnay | 0.974 ± 0.012 | 0.938 ± 0.062 |
| CNN + ECA, mean pool | Vidal | 0.766 ± 0.022 | 0.831 ± 0.018 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 243.2 | 0.8 | 1.6 | 2.4 |
| CNN + ECA, mean pool | Cab Franc | 1.8 | 203.0 | 11.2 | 34.0 |
| CNN + ECA, mean pool | Chardonnay | 0.2 | 3.6 | 243.4 | 2.8 |
| CNN + ECA, mean pool | Vidal | 15.4 | 39.0 | 4.2 | 191.4 |
