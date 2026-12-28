# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.882 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.915 ± 0.046 | 0.920 ± 0.022 |
| CNN, mean pool | Cab Franc | 0.847 ± 0.044 | 0.853 ± 0.031 |
| CNN, mean pool | Chardonnay | 0.949 ± 0.012 | 0.919 ± 0.018 |
| CNN, mean pool | Vidal | 0.816 ± 0.039 | 0.835 ± 0.032 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 227.0 | 8.4 | 3.8 | 8.8 |
| CNN, mean pool | Cab Franc | 6.2 | 211.8 | 9.4 | 22.6 |
| CNN, mean pool | Chardonnay | 3.4 | 0.4 | 237.2 | 9.0 |
| CNN, mean pool | Vidal | 10.2 | 28.0 | 7.8 | 204.0 |
