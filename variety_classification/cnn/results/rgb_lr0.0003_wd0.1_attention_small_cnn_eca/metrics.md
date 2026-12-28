# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.875 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.904 ± 0.014 | 0.867 ± 0.012 |
| CNN + ECA, attention pool | Cab Franc | 0.856 ± 0.033 | 0.909 ± 0.044 |
| CNN + ECA, attention pool | Chardonnay | 0.923 ± 0.024 | 0.885 ± 0.044 |
| CNN + ECA, attention pool | Vidal | 0.818 ± 0.042 | 0.845 ± 0.035 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 224.2 | 1.2 | 14.2 | 8.4 |
| CNN + ECA, attention pool | Cab Franc | 5.4 | 214.0 | 10.6 | 20.0 |
| CNN + ECA, attention pool | Chardonnay | 9.6 | 0.4 | 230.8 | 9.2 |
| CNN + ECA, attention pool | Vidal | 19.4 | 20.4 | 5.6 | 204.6 |
