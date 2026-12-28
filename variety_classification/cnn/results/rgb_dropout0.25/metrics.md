# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.891 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.920 ± 0.054 | 0.907 ± 0.024 |
| CNN, mean pool | Cab Franc | 0.889 ± 0.024 | 0.869 ± 0.049 |
| CNN, mean pool | Chardonnay | 0.960 ± 0.008 | 0.918 ± 0.030 |
| CNN, mean pool | Vidal | 0.794 ± 0.045 | 0.870 ± 0.034 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 228.2 | 5.6 | 7.6 | 6.6 |
| CNN, mean pool | Cab Franc | 4.2 | 222.2 | 6.4 | 17.2 |
| CNN, mean pool | Chardonnay | 3.8 | 0.0 | 240.0 | 6.2 |
| CNN, mean pool | Vidal | 15.2 | 28.8 | 7.6 | 198.4 |
