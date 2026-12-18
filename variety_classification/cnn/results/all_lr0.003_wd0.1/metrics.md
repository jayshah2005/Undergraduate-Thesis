# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.856 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.964 ± 0.026 | 0.923 ± 0.036 |
| CNN, mean pool | Cab Franc | 0.770 ± 0.033 | 0.822 ± 0.017 |
| CNN, mean pool | Chardonnay | 0.947 ± 0.044 | 0.930 ± 0.035 |
| CNN, mean pool | Vidal | 0.743 ± 0.046 | 0.746 ± 0.038 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 239.0 | 0.2 | 4.6 | 4.2 |
| CNN, mean pool | Cab Franc | 1.6 | 192.6 | 5.4 | 50.4 |
| CNN, mean pool | Chardonnay | 1.0 | 3.0 | 236.8 | 9.2 |
| CNN, mean pool | Vidal | 17.6 | 38.6 | 8.0 | 185.8 |
