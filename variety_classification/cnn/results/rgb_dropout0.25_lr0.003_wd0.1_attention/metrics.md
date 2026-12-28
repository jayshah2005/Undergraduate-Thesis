# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.869 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.886 ± 0.035 | 0.889 ± 0.040 |
| CNN, attention pool | Cab Franc | 0.861 ± 0.040 | 0.872 ± 0.029 |
| CNN, attention pool | Chardonnay | 0.933 ± 0.023 | 0.883 ± 0.044 |
| CNN, attention pool | Vidal | 0.797 ± 0.042 | 0.838 ± 0.038 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 219.8 | 3.4 | 13.8 | 11.0 |
| CNN, attention pool | Cab Franc | 7.8 | 215.2 | 9.4 | 17.6 |
| CNN, attention pool | Chardonnay | 6.2 | 0.2 | 233.2 | 10.4 |
| CNN, attention pool | Vidal | 14.0 | 28.4 | 8.4 | 199.2 |
