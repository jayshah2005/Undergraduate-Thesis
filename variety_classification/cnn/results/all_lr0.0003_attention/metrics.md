# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.886 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.929 ± 0.022 | 0.973 ± 0.027 |
| CNN, attention pool | Cab Franc | 0.847 ± 0.034 | 0.808 ± 0.020 |
| CNN, attention pool | Chardonnay | 0.984 ± 0.006 | 0.937 ± 0.045 |
| CNN, attention pool | Vidal | 0.786 ± 0.028 | 0.838 ± 0.059 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 230.4 | 0.2 | 7.8 | 9.6 |
| CNN, attention pool | Cab Franc | 1.6 | 211.8 | 8.8 | 27.8 |
| CNN, attention pool | Chardonnay | 0.4 | 1.8 | 246.0 | 1.8 |
| CNN, attention pool | Vidal | 4.4 | 48.6 | 0.6 | 196.4 |
