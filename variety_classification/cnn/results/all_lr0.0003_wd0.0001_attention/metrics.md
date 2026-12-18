# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.882 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.919 ± 0.042 | 0.968 ± 0.030 |
| CNN, attention pool | Cab Franc | 0.844 ± 0.038 | 0.823 ± 0.037 |
| CNN, attention pool | Chardonnay | 0.970 ± 0.032 | 0.922 ± 0.018 |
| CNN, attention pool | Vidal | 0.796 ± 0.053 | 0.832 ± 0.076 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 228.0 | 0.2 | 11.6 | 8.2 |
| CNN, attention pool | Cab Franc | 1.0 | 211.0 | 8.4 | 29.6 |
| CNN, attention pool | Chardonnay | 0.4 | 2.2 | 242.6 | 4.8 |
| CNN, attention pool | Vidal | 6.4 | 43.8 | 0.8 | 199.0 |
