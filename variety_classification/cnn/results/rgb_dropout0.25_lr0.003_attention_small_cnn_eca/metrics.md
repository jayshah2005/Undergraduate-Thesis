# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.900 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.917 ± 0.037 | 0.937 ± 0.041 |
| CNN + ECA, attention pool | Cab Franc | 0.908 ± 0.019 | 0.901 ± 0.044 |
| CNN + ECA, attention pool | Chardonnay | 0.957 ± 0.012 | 0.893 ± 0.056 |
| CNN + ECA, attention pool | Vidal | 0.818 ± 0.048 | 0.875 ± 0.009 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 227.4 | 1.4 | 7.6 | 11.6 |
| CNN + ECA, attention pool | Cab Franc | 4.8 | 227.0 | 6.8 | 11.4 |
| CNN + ECA, attention pool | Chardonnay | 3.4 | 1.0 | 239.2 | 6.4 |
| CNN + ECA, attention pool | Vidal | 7.4 | 23.0 | 15.0 | 204.6 |
