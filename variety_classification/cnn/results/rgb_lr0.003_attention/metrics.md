# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.880 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.881 ± 0.055 | 0.925 ± 0.019 |
| CNN, attention pool | Cab Franc | 0.870 ± 0.023 | 0.875 ± 0.029 |
| CNN, attention pool | Chardonnay | 0.938 ± 0.020 | 0.894 ± 0.030 |
| CNN, attention pool | Vidal | 0.831 ± 0.024 | 0.831 ± 0.018 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 218.6 | 4.6 | 11.8 | 13.0 |
| CNN, attention pool | Cab Franc | 5.2 | 217.6 | 7.8 | 19.4 |
| CNN, attention pool | Chardonnay | 5.6 | 0.0 | 234.4 | 10.0 |
| CNN, attention pool | Vidal | 7.0 | 26.8 | 8.4 | 207.8 |
