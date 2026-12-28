# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.885 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.901 ± 0.041 | 0.881 ± 0.049 |
| CNN + ECA, attention pool | Cab Franc | 0.888 ± 0.016 | 0.913 ± 0.034 |
| CNN + ECA, attention pool | Chardonnay | 0.933 ± 0.029 | 0.894 ± 0.023 |
| CNN + ECA, attention pool | Vidal | 0.818 ± 0.018 | 0.851 ± 0.027 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 223.4 | 1.0 | 8.8 | 14.8 |
| CNN + ECA, attention pool | Cab Franc | 5.2 | 222.0 | 9.8 | 13.0 |
| CNN + ECA, attention pool | Chardonnay | 8.4 | 0.4 | 233.2 | 8.0 |
| CNN + ECA, attention pool | Vidal | 16.6 | 20.0 | 9.0 | 204.4 |
