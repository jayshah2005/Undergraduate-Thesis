# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.874 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.902 ± 0.049 | 0.896 ± 0.026 |
| CNN, attention pool | Cab Franc | 0.874 ± 0.018 | 0.850 ± 0.018 |
| CNN, attention pool | Chardonnay | 0.925 ± 0.026 | 0.896 ± 0.034 |
| CNN, attention pool | Vidal | 0.795 ± 0.008 | 0.855 ± 0.025 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 223.8 | 3.0 | 14.0 | 7.2 |
| CNN, attention pool | Cab Franc | 5.4 | 218.6 | 6.6 | 19.4 |
| CNN, attention pool | Chardonnay | 10.8 | 0.6 | 231.2 | 7.4 |
| CNN, attention pool | Vidal | 9.6 | 35.0 | 6.6 | 198.8 |
