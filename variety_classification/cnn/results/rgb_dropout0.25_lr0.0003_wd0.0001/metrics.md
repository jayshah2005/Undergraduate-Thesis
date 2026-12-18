# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.899 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.956 ± 0.024 | 0.912 ± 0.030 |
| CNN, mean pool | Cab Franc | 0.886 ± 0.029 | 0.869 ± 0.017 |
| CNN, mean pool | Chardonnay | 0.959 ± 0.012 | 0.936 ± 0.037 |
| CNN, mean pool | Vidal | 0.795 ± 0.039 | 0.876 ± 0.017 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 237.0 | 1.0 | 3.8 | 6.2 |
| CNN, mean pool | Cab Franc | 4.0 | 221.4 | 8.2 | 16.4 |
| CNN, mean pool | Chardonnay | 4.8 | 0.0 | 239.8 | 5.4 |
| CNN, mean pool | Vidal | 14.2 | 32.4 | 4.6 | 198.8 |
