# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.872 ± 0.005 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.882 ± 0.027 | 0.904 ± 0.025 |
| CNN, attention pool | Cab Franc | 0.867 ± 0.017 | 0.880 ± 0.027 |
| CNN, attention pool | Chardonnay | 0.919 ± 0.011 | 0.884 ± 0.032 |
| CNN, attention pool | Vidal | 0.818 ± 0.018 | 0.820 ± 0.009 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 218.8 | 3.0 | 12.4 | 13.8 |
| CNN, attention pool | Cab Franc | 4.2 | 216.8 | 9.4 | 19.6 |
| CNN, attention pool | Chardonnay | 8.6 | 0.2 | 229.8 | 11.4 |
| CNN, attention pool | Vidal | 10.4 | 26.6 | 8.6 | 204.4 |
