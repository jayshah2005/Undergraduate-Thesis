# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.908 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.927 ± 0.029 | 0.932 ± 0.023 |
| CNN, mean pool | Cab Franc | 0.900 ± 0.017 | 0.914 ± 0.026 |
| CNN, mean pool | Chardonnay | 0.958 ± 0.013 | 0.926 ± 0.015 |
| CNN, mean pool | Vidal | 0.846 ± 0.046 | 0.860 ± 0.030 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 230.0 | 0.4 | 7.8 | 9.8 |
| CNN, mean pool | Cab Franc | 2.4 | 225.0 | 5.2 | 17.4 |
| CNN, mean pool | Chardonnay | 3.2 | 0.0 | 239.6 | 7.2 |
| CNN, mean pool | Vidal | 11.2 | 21.0 | 6.2 | 211.6 |
