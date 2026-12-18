# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.843 ± 0.024 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.926 ± 0.030 | 0.901 ± 0.089 |
| CNN + ECA, attention pool | Cab Franc | 0.805 ± 0.105 | 0.795 ± 0.077 |
| CNN + ECA, attention pool | Chardonnay | 0.933 ± 0.082 | 0.961 ± 0.029 |
| CNN + ECA, attention pool | Vidal | 0.711 ± 0.052 | 0.741 ± 0.052 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 229.6 | 1.6 | 5.6 | 11.2 |
| CNN + ECA, attention pool | Cab Franc | 2.2 | 201.2 | 1.8 | 44.8 |
| CNN + ECA, attention pool | Chardonnay | 0.4 | 9.0 | 233.2 | 7.4 |
| CNN + ECA, attention pool | Vidal | 25.2 | 44.4 | 2.6 | 177.8 |
