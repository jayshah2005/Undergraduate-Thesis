# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.869 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.925 ± 0.053 | 0.892 ± 0.051 |
| CNN, attention pool | Cab Franc | 0.794 ± 0.088 | 0.854 ± 0.048 |
| CNN, attention pool | Chardonnay | 0.968 ± 0.033 | 0.944 ± 0.034 |
| CNN, attention pool | Vidal | 0.788 ± 0.034 | 0.799 ± 0.097 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 229.4 | 0.0 | 8.2 | 10.4 |
| CNN, attention pool | Cab Franc | 7.8 | 198.6 | 4.2 | 39.4 |
| CNN, attention pool | Chardonnay | 3.8 | 1.6 | 242.0 | 2.6 |
| CNN, attention pool | Vidal | 17.2 | 33.6 | 2.2 | 197.0 |
