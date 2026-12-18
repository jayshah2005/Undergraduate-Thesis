# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.870 ± 0.026 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.965 ± 0.032 | 0.922 ± 0.062 |
| CNN, mean pool | Cab Franc | 0.802 ± 0.054 | 0.832 ± 0.078 |
| CNN, mean pool | Chardonnay | 0.943 ± 0.071 | 0.937 ± 0.031 |
| CNN, mean pool | Vidal | 0.771 ± 0.038 | 0.799 ± 0.074 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 239.2 | 0.0 | 4.0 | 4.8 |
| CNN, mean pool | Cab Franc | 4.6 | 200.4 | 9.4 | 35.6 |
| CNN, mean pool | Chardonnay | 1.6 | 2.8 | 235.8 | 9.8 |
| CNN, mean pool | Vidal | 14.8 | 39.6 | 2.8 | 192.8 |
