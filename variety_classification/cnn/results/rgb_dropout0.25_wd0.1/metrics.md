# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.893 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.898 ± 0.045 | 0.924 ± 0.046 |
| CNN, mean pool | Cab Franc | 0.899 ± 0.019 | 0.876 ± 0.030 |
| CNN, mean pool | Chardonnay | 0.958 ± 0.018 | 0.914 ± 0.023 |
| CNN, mean pool | Vidal | 0.817 ± 0.023 | 0.858 ± 0.017 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 222.6 | 2.4 | 11.6 | 11.4 |
| CNN, mean pool | Cab Franc | 5.0 | 224.8 | 4.6 | 15.6 |
| CNN, mean pool | Chardonnay | 3.6 | 0.0 | 239.6 | 6.8 |
| CNN, mean pool | Vidal | 9.8 | 29.6 | 6.4 | 204.2 |
