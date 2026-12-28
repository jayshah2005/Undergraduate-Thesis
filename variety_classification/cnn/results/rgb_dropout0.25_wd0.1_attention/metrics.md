# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.879 ± 0.023 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.884 ± 0.064 | 0.919 ± 0.027 |
| CNN, attention pool | Cab Franc | 0.870 ± 0.026 | 0.876 ± 0.035 |
| CNN, attention pool | Chardonnay | 0.944 ± 0.007 | 0.898 ± 0.049 |
| CNN, attention pool | Vidal | 0.819 ± 0.040 | 0.829 ± 0.023 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 219.2 | 3.2 | 11.6 | 14.0 |
| CNN, attention pool | Cab Franc | 3.6 | 217.6 | 9.4 | 19.4 |
| CNN, attention pool | Chardonnay | 5.0 | 0.2 | 236.0 | 8.8 |
| CNN, attention pool | Vidal | 10.8 | 27.8 | 6.6 | 204.8 |
