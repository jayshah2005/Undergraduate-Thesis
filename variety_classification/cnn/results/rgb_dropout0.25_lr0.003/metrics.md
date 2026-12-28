# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.893 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.940 ± 0.024 | 0.937 ± 0.041 |
| CNN, mean pool | Cab Franc | 0.906 ± 0.027 | 0.873 ± 0.020 |
| CNN, mean pool | Chardonnay | 0.960 ± 0.013 | 0.887 ± 0.034 |
| CNN, mean pool | Vidal | 0.767 ± 0.031 | 0.880 ± 0.033 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 233.0 | 1.4 | 6.0 | 7.6 |
| CNN, mean pool | Cab Franc | 3.6 | 226.6 | 5.8 | 14.0 |
| CNN, mean pool | Chardonnay | 4.4 | 0.6 | 240.0 | 5.0 |
| CNN, mean pool | Vidal | 8.0 | 31.0 | 19.2 | 191.8 |
