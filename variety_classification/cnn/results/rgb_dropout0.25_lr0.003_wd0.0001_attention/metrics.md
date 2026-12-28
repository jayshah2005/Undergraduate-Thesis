# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.876 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.869 ± 0.030 | 0.917 ± 0.037 |
| CNN, attention pool | Cab Franc | 0.877 ± 0.035 | 0.885 ± 0.009 |
| CNN, attention pool | Chardonnay | 0.942 ± 0.014 | 0.883 ± 0.035 |
| CNN, attention pool | Vidal | 0.818 ± 0.023 | 0.825 ± 0.026 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 215.6 | 0.4 | 16.6 | 15.4 |
| CNN, attention pool | Cab Franc | 3.4 | 219.2 | 9.2 | 18.2 |
| CNN, attention pool | Chardonnay | 4.8 | 0.0 | 235.4 | 9.8 |
| CNN, attention pool | Vidal | 11.6 | 28.2 | 5.8 | 204.4 |
