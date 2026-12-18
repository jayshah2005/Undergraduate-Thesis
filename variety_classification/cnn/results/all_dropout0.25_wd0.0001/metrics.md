# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.862 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.919 ± 0.074 | 0.971 ± 0.026 |
| CNN, mean pool | Cab Franc | 0.782 ± 0.035 | 0.810 ± 0.026 |
| CNN, mean pool | Chardonnay | 0.978 ± 0.018 | 0.889 ± 0.056 |
| CNN, mean pool | Vidal | 0.770 ± 0.073 | 0.784 ± 0.019 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 227.8 | 0.2 | 13.2 | 6.8 |
| CNN, mean pool | Cab Franc | 0.0 | 195.6 | 11.8 | 42.6 |
| CNN, mean pool | Chardonnay | 1.2 | 0.4 | 244.6 | 3.8 |
| CNN, mean pool | Vidal | 6.0 | 45.4 | 6.2 | 192.4 |
