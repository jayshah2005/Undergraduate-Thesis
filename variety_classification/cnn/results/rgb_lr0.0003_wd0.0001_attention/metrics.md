# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.864 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.888 ± 0.059 | 0.878 ± 0.030 |
| CNN, attention pool | Cab Franc | 0.848 ± 0.021 | 0.881 ± 0.027 |
| CNN, attention pool | Chardonnay | 0.917 ± 0.026 | 0.870 ± 0.033 |
| CNN, attention pool | Vidal | 0.805 ± 0.027 | 0.832 ± 0.038 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 220.2 | 2.4 | 15.4 | 10.0 |
| CNN, attention pool | Cab Franc | 7.2 | 212.0 | 9.8 | 21.0 |
| CNN, attention pool | Chardonnay | 10.4 | 0.6 | 229.2 | 9.8 |
| CNN, attention pool | Vidal | 13.4 | 25.8 | 9.6 | 201.2 |
