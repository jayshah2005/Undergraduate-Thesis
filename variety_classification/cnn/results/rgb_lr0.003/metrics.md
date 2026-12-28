# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.886 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.918 ± 0.040 | 0.916 ± 0.028 |
| CNN, mean pool | Cab Franc | 0.886 ± 0.014 | 0.876 ± 0.052 |
| CNN, mean pool | Chardonnay | 0.950 ± 0.008 | 0.899 ± 0.031 |
| CNN, mean pool | Vidal | 0.791 ± 0.056 | 0.856 ± 0.029 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 227.6 | 2.2 | 9.2 | 9.0 |
| CNN, mean pool | Cab Franc | 5.2 | 221.6 | 6.0 | 17.2 |
| CNN, mean pool | Chardonnay | 5.2 | 0.2 | 237.6 | 7.0 |
| CNN, mean pool | Vidal | 10.6 | 29.8 | 11.8 | 197.8 |
