# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.901 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.933 ± 0.034 | 0.916 ± 0.049 |
| CNN + ECA, attention pool | Cab Franc | 0.886 ± 0.029 | 0.920 ± 0.030 |
| CNN + ECA, attention pool | Chardonnay | 0.956 ± 0.022 | 0.891 ± 0.028 |
| CNN + ECA, attention pool | Vidal | 0.830 ± 0.040 | 0.881 ± 0.027 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 231.4 | 0.4 | 6.8 | 9.4 |
| CNN + ECA, attention pool | Cab Franc | 6.4 | 221.4 | 9.8 | 12.4 |
| CNN + ECA, attention pool | Chardonnay | 3.8 | 0.6 | 239.0 | 6.6 |
| CNN + ECA, attention pool | Vidal | 11.4 | 18.4 | 12.8 | 207.4 |
