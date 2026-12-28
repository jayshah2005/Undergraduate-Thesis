# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.877 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.906 ± 0.051 | 0.917 ± 0.029 |
| CNN, attention pool | Cab Franc | 0.877 ± 0.019 | 0.847 ± 0.022 |
| CNN, attention pool | Chardonnay | 0.926 ± 0.019 | 0.894 ± 0.043 |
| CNN, attention pool | Vidal | 0.798 ± 0.027 | 0.851 ± 0.011 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 224.6 | 3.0 | 13.2 | 7.2 |
| CNN, attention pool | Cab Franc | 5.2 | 219.2 | 7.0 | 18.6 |
| CNN, attention pool | Chardonnay | 8.6 | 0.6 | 231.6 | 9.2 |
| CNN, attention pool | Vidal | 6.8 | 36.0 | 7.8 | 199.4 |
