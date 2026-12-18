# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.872 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.932 ± 0.032 | 0.983 ± 0.016 |
| CNN, attention pool | Cab Franc | 0.818 ± 0.077 | 0.804 ± 0.027 |
| CNN, attention pool | Chardonnay | 0.963 ± 0.026 | 0.963 ± 0.014 |
| CNN, attention pool | Vidal | 0.777 ± 0.031 | 0.764 ± 0.090 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 231.2 | 2.8 | 2.8 | 11.2 |
| CNN, attention pool | Cab Franc | 0.8 | 204.4 | 1.0 | 43.8 |
| CNN, attention pool | Chardonnay | 0.0 | 1.0 | 240.8 | 8.2 |
| CNN, attention pool | Vidal | 3.4 | 46.8 | 5.6 | 194.2 |
