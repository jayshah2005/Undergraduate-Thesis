# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.862 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.881 ± 0.037 | 0.861 ± 0.037 |
| CNN, attention pool | Cab Franc | 0.848 ± 0.019 | 0.890 ± 0.032 |
| CNN, attention pool | Chardonnay | 0.909 ± 0.012 | 0.878 ± 0.035 |
| CNN, attention pool | Vidal | 0.812 ± 0.023 | 0.824 ± 0.021 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 218.4 | 1.8 | 15.8 | 12.0 |
| CNN, attention pool | Cab Franc | 6.8 | 212.0 | 10.2 | 21.0 |
| CNN, attention pool | Chardonnay | 12.0 | 0.4 | 227.2 | 10.4 |
| CNN, attention pool | Vidal | 16.8 | 24.2 | 6.0 | 203.0 |
