# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.870 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.933 ± 0.039 | 0.913 ± 0.065 |
| CNN, mean pool | Cab Franc | 0.790 ± 0.042 | 0.878 ± 0.086 |
| CNN, mean pool | Chardonnay | 0.984 ± 0.008 | 0.919 ± 0.030 |
| CNN, mean pool | Vidal | 0.773 ± 0.045 | 0.783 ± 0.043 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 231.4 | 0.0 | 6.8 | 9.8 |
| CNN, mean pool | Cab Franc | 0.6 | 197.6 | 10.4 | 41.4 |
| CNN, mean pool | Chardonnay | 0.4 | 0.4 | 246.0 | 3.2 |
| CNN, mean pool | Vidal | 22.6 | 29.6 | 4.6 | 193.2 |
