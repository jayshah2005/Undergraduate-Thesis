# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.873 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.880 ± 0.065 | 0.882 ± 0.034 |
| CNN, attention pool | Cab Franc | 0.892 ± 0.029 | 0.865 ± 0.037 |
| CNN, attention pool | Chardonnay | 0.920 ± 0.029 | 0.886 ± 0.063 |
| CNN, attention pool | Vidal | 0.798 ± 0.032 | 0.863 ± 0.047 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 218.2 | 2.2 | 17.2 | 10.4 |
| CNN, attention pool | Cab Franc | 4.4 | 223.0 | 8.2 | 14.4 |
| CNN, attention pool | Chardonnay | 12.2 | 0.4 | 230.0 | 7.4 |
| CNN, attention pool | Vidal | 12.4 | 32.4 | 5.6 | 199.6 |
