# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.882 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.902 ± 0.048 | 0.920 ± 0.024 |
| CNN, attention pool | Cab Franc | 0.878 ± 0.024 | 0.868 ± 0.031 |
| CNN, attention pool | Chardonnay | 0.942 ± 0.016 | 0.906 ± 0.033 |
| CNN, attention pool | Vidal | 0.807 ± 0.045 | 0.836 ± 0.025 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 223.6 | 1.4 | 11.4 | 11.6 |
| CNN, attention pool | Cab Franc | 4.6 | 219.6 | 6.4 | 19.4 |
| CNN, attention pool | Chardonnay | 5.6 | 0.2 | 235.4 | 8.8 |
| CNN, attention pool | Vidal | 9.2 | 32.0 | 7.0 | 201.8 |
