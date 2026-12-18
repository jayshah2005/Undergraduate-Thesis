# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.875 ± 0.022 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.931 ± 0.030 | 0.924 ± 0.048 |
| CNN, attention pool | Cab Franc | 0.826 ± 0.058 | 0.827 ± 0.037 |
| CNN, attention pool | Chardonnay | 0.980 ± 0.025 | 0.908 ± 0.047 |
| CNN, attention pool | Vidal | 0.765 ± 0.028 | 0.845 ± 0.045 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 230.8 | 0.6 | 11.6 | 5.0 |
| CNN, attention pool | Cab Franc | 3.6 | 206.4 | 11.2 | 28.8 |
| CNN, attention pool | Chardonnay | 2.0 | 1.0 | 245.0 | 2.0 |
| CNN, attention pool | Vidal | 13.8 | 42.2 | 2.8 | 191.2 |
