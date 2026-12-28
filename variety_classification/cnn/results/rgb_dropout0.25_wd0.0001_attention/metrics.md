# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.889 ± 0.008 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.893 ± 0.041 | 0.930 ± 0.022 |
| CNN, attention pool | Cab Franc | 0.875 ± 0.026 | 0.892 ± 0.013 |
| CNN, attention pool | Chardonnay | 0.946 ± 0.010 | 0.894 ± 0.023 |
| CNN, attention pool | Vidal | 0.841 ± 0.021 | 0.842 ± 0.024 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 221.4 | 2.0 | 12.6 | 12.0 |
| CNN, attention pool | Cab Franc | 2.6 | 218.8 | 10.2 | 18.4 |
| CNN, attention pool | Chardonnay | 4.4 | 0.0 | 236.4 | 9.2 |
| CNN, attention pool | Vidal | 9.8 | 24.6 | 5.4 | 210.2 |
