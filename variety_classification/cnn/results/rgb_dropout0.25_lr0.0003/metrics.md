# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.895 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.937 ± 0.033 | 0.914 ± 0.028 |
| CNN, mean pool | Cab Franc | 0.886 ± 0.028 | 0.872 ± 0.020 |
| CNN, mean pool | Chardonnay | 0.954 ± 0.009 | 0.913 ± 0.028 |
| CNN, mean pool | Vidal | 0.803 ± 0.046 | 0.880 ± 0.022 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 232.4 | 1.0 | 9.0 | 5.6 |
| CNN, mean pool | Cab Franc | 3.8 | 221.4 | 8.8 | 16.0 |
| CNN, mean pool | Chardonnay | 5.6 | 0.2 | 238.4 | 5.8 |
| CNN, mean pool | Vidal | 12.6 | 31.4 | 5.2 | 200.8 |
