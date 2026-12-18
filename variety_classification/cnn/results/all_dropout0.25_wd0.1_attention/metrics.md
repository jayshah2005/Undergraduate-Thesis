# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.875 ± 0.024 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.957 ± 0.019 | 0.910 ± 0.075 |
| CNN, attention pool | Cab Franc | 0.830 ± 0.110 | 0.836 ± 0.063 |
| CNN, attention pool | Chardonnay | 0.957 ± 0.045 | 0.961 ± 0.034 |
| CNN, attention pool | Vidal | 0.757 ± 0.016 | 0.809 ± 0.086 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 237.4 | 0.0 | 4.6 | 6.0 |
| CNN, attention pool | Cab Franc | 3.4 | 207.6 | 3.0 | 36.0 |
| CNN, attention pool | Chardonnay | 5.0 | 0.8 | 239.2 | 5.0 |
| CNN, attention pool | Vidal | 16.2 | 42.0 | 2.6 | 189.2 |
