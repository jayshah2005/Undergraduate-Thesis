# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.894 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.915 ± 0.056 | 0.917 ± 0.026 |
| CNN, mean pool | Cab Franc | 0.906 ± 0.023 | 0.875 ± 0.030 |
| CNN, mean pool | Chardonnay | 0.956 ± 0.009 | 0.910 ± 0.036 |
| CNN, mean pool | Vidal | 0.798 ± 0.026 | 0.875 ± 0.036 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 227.0 | 0.8 | 10.6 | 9.6 |
| CNN, mean pool | Cab Franc | 5.0 | 226.4 | 6.0 | 12.6 |
| CNN, mean pool | Chardonnay | 4.0 | 0.2 | 239.0 | 6.8 |
| CNN, mean pool | Vidal | 11.8 | 31.6 | 7.2 | 199.4 |
