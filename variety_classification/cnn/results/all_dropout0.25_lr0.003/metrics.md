# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.875 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.946 ± 0.037 | 0.942 ± 0.052 |
| CNN, mean pool | Cab Franc | 0.826 ± 0.071 | 0.845 ± 0.080 |
| CNN, mean pool | Chardonnay | 0.933 ± 0.058 | 0.952 ± 0.052 |
| CNN, mean pool | Vidal | 0.795 ± 0.032 | 0.787 ± 0.080 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 234.6 | 0.2 | 5.2 | 8.0 |
| CNN, mean pool | Cab Franc | 0.2 | 206.6 | 4.4 | 38.8 |
| CNN, mean pool | Chardonnay | 0.0 | 7.2 | 233.2 | 9.6 |
| CNN, mean pool | Vidal | 14.4 | 33.6 | 3.2 | 198.8 |
