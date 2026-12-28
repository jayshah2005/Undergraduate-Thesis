# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.879 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.896 ± 0.039 | 0.907 ± 0.025 |
| CNN, mean pool | Cab Franc | 0.886 ± 0.022 | 0.861 ± 0.043 |
| CNN, mean pool | Chardonnay | 0.948 ± 0.011 | 0.899 ± 0.028 |
| CNN, mean pool | Vidal | 0.787 ± 0.068 | 0.854 ± 0.038 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 222.2 | 4.6 | 8.4 | 12.8 |
| CNN, mean pool | Cab Franc | 5.8 | 221.4 | 7.6 | 15.2 |
| CNN, mean pool | Chardonnay | 6.6 | 0.2 | 237.0 | 6.2 |
| CNN, mean pool | Vidal | 10.6 | 31.6 | 11.0 | 196.8 |
