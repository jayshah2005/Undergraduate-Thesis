# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.888 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.939 ± 0.031 | 0.897 ± 0.026 |
| CNN, mean pool | Cab Franc | 0.858 ± 0.029 | 0.872 ± 0.042 |
| CNN, mean pool | Chardonnay | 0.945 ± 0.010 | 0.912 ± 0.034 |
| CNN, mean pool | Vidal | 0.809 ± 0.049 | 0.871 ± 0.024 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 232.8 | 1.2 | 7.4 | 6.6 |
| CNN, mean pool | Cab Franc | 8.2 | 214.6 | 10.4 | 16.8 |
| CNN, mean pool | Chardonnay | 7.0 | 0.0 | 236.2 | 6.8 |
| CNN, mean pool | Vidal | 11.8 | 30.8 | 5.2 | 202.2 |
