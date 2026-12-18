# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.874 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.874 ± 0.054 | 0.898 ± 0.044 |
| CNN, attention pool | Cab Franc | 0.872 ± 0.024 | 0.885 ± 0.023 |
| CNN, attention pool | Chardonnay | 0.928 ± 0.029 | 0.868 ± 0.036 |
| CNN, attention pool | Vidal | 0.820 ± 0.014 | 0.846 ± 0.028 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 216.8 | 2.0 | 18.0 | 11.2 |
| CNN, attention pool | Cab Franc | 4.0 | 218.0 | 11.0 | 17.0 |
| CNN, attention pool | Chardonnay | 8.2 | 0.4 | 232.0 | 9.4 |
| CNN, attention pool | Vidal | 12.4 | 26.0 | 6.6 | 205.0 |
