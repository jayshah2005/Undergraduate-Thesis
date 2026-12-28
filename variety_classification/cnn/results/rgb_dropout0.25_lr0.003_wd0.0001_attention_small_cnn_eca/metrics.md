# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.897 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.898 ± 0.053 | 0.934 ± 0.021 |
| CNN + ECA, attention pool | Cab Franc | 0.902 ± 0.019 | 0.902 ± 0.053 |
| CNN + ECA, attention pool | Chardonnay | 0.963 ± 0.021 | 0.891 ± 0.027 |
| CNN + ECA, attention pool | Vidal | 0.824 ± 0.059 | 0.865 ± 0.020 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 222.6 | 2.0 | 10.8 | 12.6 |
| CNN + ECA, attention pool | Cab Franc | 4.8 | 225.4 | 6.4 | 13.4 |
| CNN + ECA, attention pool | Chardonnay | 2.8 | 0.2 | 240.8 | 6.2 |
| CNN + ECA, attention pool | Vidal | 8.2 | 23.2 | 12.6 | 206.0 |
