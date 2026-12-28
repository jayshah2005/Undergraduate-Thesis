# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.885 ± 0.008 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.907 ± 0.014 | 0.895 ± 0.036 |
| CNN + ECA, attention pool | Cab Franc | 0.865 ± 0.009 | 0.920 ± 0.024 |
| CNN + ECA, attention pool | Chardonnay | 0.930 ± 0.021 | 0.897 ± 0.031 |
| CNN + ECA, attention pool | Vidal | 0.838 ± 0.012 | 0.832 ± 0.014 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 225.0 | 0.8 | 9.6 | 12.6 |
| CNN + ECA, attention pool | Cab Franc | 4.8 | 216.2 | 8.8 | 20.2 |
| CNN + ECA, attention pool | Chardonnay | 7.0 | 1.0 | 232.4 | 9.6 |
| CNN + ECA, attention pool | Vidal | 15.0 | 17.2 | 8.4 | 209.4 |
