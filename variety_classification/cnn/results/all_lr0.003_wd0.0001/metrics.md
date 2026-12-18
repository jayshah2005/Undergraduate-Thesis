# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.868 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.943 ± 0.057 | 0.939 ± 0.073 |
| CNN, mean pool | Cab Franc | 0.846 ± 0.045 | 0.806 ± 0.055 |
| CNN, mean pool | Chardonnay | 0.910 ± 0.069 | 0.958 ± 0.033 |
| CNN, mean pool | Vidal | 0.774 ± 0.039 | 0.791 ± 0.067 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 233.8 | 0.0 | 8.2 | 6.0 |
| CNN, mean pool | Cab Franc | 2.4 | 211.6 | 1.4 | 34.6 |
| CNN, mean pool | Chardonnay | 0.4 | 10.8 | 227.6 | 11.2 |
| CNN, mean pool | Vidal | 13.8 | 41.8 | 0.8 | 193.6 |
