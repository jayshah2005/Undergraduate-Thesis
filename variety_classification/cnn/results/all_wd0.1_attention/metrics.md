# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.850 ± 0.032 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.874 ± 0.049 | 0.904 ± 0.106 |
| CNN, attention pool | Cab Franc | 0.794 ± 0.093 | 0.858 ± 0.104 |
| CNN, attention pool | Chardonnay | 0.945 ± 0.048 | 0.891 ± 0.108 |
| CNN, attention pool | Vidal | 0.787 ± 0.076 | 0.794 ± 0.056 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 216.8 | 0.2 | 18.0 | 13.0 |
| CNN, attention pool | Cab Franc | 7.0 | 198.6 | 8.4 | 36.0 |
| CNN, attention pool | Chardonnay | 5.6 | 4.2 | 236.2 | 4.0 |
| CNN, attention pool | Vidal | 12.4 | 34.0 | 6.8 | 196.8 |
