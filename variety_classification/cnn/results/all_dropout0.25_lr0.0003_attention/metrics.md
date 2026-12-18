# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.872 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.923 ± 0.017 | 0.907 ± 0.054 |
| CNN, attention pool | Cab Franc | 0.816 ± 0.049 | 0.854 ± 0.045 |
| CNN, attention pool | Chardonnay | 0.975 ± 0.015 | 0.925 ± 0.029 |
| CNN, attention pool | Vidal | 0.774 ± 0.048 | 0.809 ± 0.075 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 228.8 | 0.6 | 9.8 | 8.8 |
| CNN, attention pool | Cab Franc | 2.6 | 204.0 | 8.0 | 35.4 |
| CNN, attention pool | Chardonnay | 1.6 | 0.8 | 243.8 | 3.8 |
| CNN, attention pool | Vidal | 20.0 | 34.4 | 2.2 | 193.4 |
