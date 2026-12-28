# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.895 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.932 ± 0.038 | 0.931 ± 0.033 |
| CNN, mean pool | Cab Franc | 0.910 ± 0.030 | 0.868 ± 0.035 |
| CNN, mean pool | Chardonnay | 0.958 ± 0.013 | 0.911 ± 0.045 |
| CNN, mean pool | Vidal | 0.782 ± 0.041 | 0.875 ± 0.035 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 231.2 | 2.8 | 6.4 | 7.6 |
| CNN, mean pool | Cab Franc | 3.6 | 227.4 | 5.0 | 14.0 |
| CNN, mean pool | Chardonnay | 4.0 | 0.0 | 239.6 | 6.4 |
| CNN, mean pool | Vidal | 9.8 | 32.2 | 12.6 | 195.4 |
