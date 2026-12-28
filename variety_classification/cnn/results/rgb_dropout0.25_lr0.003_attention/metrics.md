# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.865 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.849 ± 0.028 | 0.920 ± 0.043 |
| CNN, attention pool | Cab Franc | 0.862 ± 0.044 | 0.875 ± 0.035 |
| CNN, attention pool | Chardonnay | 0.946 ± 0.023 | 0.841 ± 0.031 |
| CNN, attention pool | Vidal | 0.802 ± 0.025 | 0.835 ± 0.047 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 210.6 | 1.4 | 21.8 | 14.2 |
| CNN, attention pool | Cab Franc | 4.8 | 215.4 | 11.8 | 18.0 |
| CNN, attention pool | Chardonnay | 5.4 | 0.0 | 236.6 | 8.0 |
| CNN, attention pool | Vidal | 8.6 | 29.6 | 11.4 | 200.4 |
