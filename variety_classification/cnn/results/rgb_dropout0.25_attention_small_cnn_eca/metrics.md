# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.900 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.906 ± 0.052 | 0.939 ± 0.030 |
| CNN + ECA, attention pool | Cab Franc | 0.900 ± 0.011 | 0.893 ± 0.024 |
| CNN + ECA, attention pool | Chardonnay | 0.966 ± 0.025 | 0.910 ± 0.028 |
| CNN + ECA, attention pool | Vidal | 0.826 ± 0.035 | 0.861 ± 0.042 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 224.8 | 1.2 | 7.4 | 14.6 |
| CNN + ECA, attention pool | Cab Franc | 2.4 | 225.0 | 8.8 | 13.8 |
| CNN + ECA, attention pool | Chardonnay | 2.4 | 0.4 | 241.6 | 5.6 |
| CNN + ECA, attention pool | Vidal | 10.2 | 25.6 | 7.8 | 206.4 |
