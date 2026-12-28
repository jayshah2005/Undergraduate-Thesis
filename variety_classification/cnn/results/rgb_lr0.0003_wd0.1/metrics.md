# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.892 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.932 ± 0.033 | 0.905 ± 0.017 |
| CNN, mean pool | Cab Franc | 0.871 ± 0.037 | 0.872 ± 0.042 |
| CNN, mean pool | Chardonnay | 0.943 ± 0.020 | 0.922 ± 0.026 |
| CNN, mean pool | Vidal | 0.822 ± 0.041 | 0.869 ± 0.023 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 231.2 | 2.0 | 7.6 | 7.2 |
| CNN, mean pool | Cab Franc | 7.0 | 217.8 | 8.8 | 16.4 |
| CNN, mean pool | Chardonnay | 6.8 | 0.0 | 235.8 | 7.4 |
| CNN, mean pool | Vidal | 10.4 | 30.4 | 3.8 | 205.4 |
