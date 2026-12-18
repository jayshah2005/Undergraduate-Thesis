# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.854 ± 0.022 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.891 ± 0.034 | 0.882 ± 0.109 |
| CNN, attention pool | Cab Franc | 0.787 ± 0.046 | 0.889 ± 0.052 |
| CNN, attention pool | Chardonnay | 0.980 ± 0.011 | 0.875 ± 0.067 |
| CNN, attention pool | Vidal | 0.759 ± 0.066 | 0.796 ± 0.078 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 221.0 | 0.0 | 10.0 | 17.0 |
| CNN, attention pool | Cab Franc | 4.6 | 196.8 | 19.0 | 29.6 |
| CNN, attention pool | Chardonnay | 0.6 | 0.4 | 245.0 | 4.0 |
| CNN, attention pool | Vidal | 28.2 | 24.4 | 7.6 | 189.8 |
