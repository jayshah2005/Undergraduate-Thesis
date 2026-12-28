# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.870 ± 0.032 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.891 ± 0.046 | 0.888 ± 0.046 |
| CNN + ECA, attention pool | Cab Franc | 0.841 ± 0.049 | 0.879 ± 0.045 |
| CNN + ECA, attention pool | Chardonnay | 0.946 ± 0.020 | 0.886 ± 0.062 |
| CNN + ECA, attention pool | Vidal | 0.800 ± 0.052 | 0.828 ± 0.039 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 221.0 | 4.0 | 8.0 | 15.0 |
| CNN + ECA, attention pool | Cab Franc | 9.2 | 210.2 | 12.0 | 18.6 |
| CNN + ECA, attention pool | Chardonnay | 5.6 | 0.0 | 236.6 | 7.8 |
| CNN + ECA, attention pool | Vidal | 13.4 | 25.2 | 11.4 | 200.0 |
