# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.879 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.958 ± 0.038 | 0.943 ± 0.037 |
| CNN, mean pool | Cab Franc | 0.829 ± 0.041 | 0.862 ± 0.056 |
| CNN, mean pool | Chardonnay | 0.946 ± 0.068 | 0.884 ± 0.082 |
| CNN, mean pool | Vidal | 0.782 ± 0.048 | 0.846 ± 0.085 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 237.6 | 0.0 | 6.8 | 3.6 |
| CNN, mean pool | Cab Franc | 2.2 | 207.2 | 15.8 | 24.8 |
| CNN, mean pool | Chardonnay | 0.4 | 3.4 | 236.4 | 9.8 |
| CNN, mean pool | Vidal | 12.2 | 31.0 | 11.2 | 195.6 |
