# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.878 ± 0.006 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.966 ± 0.040 | 0.898 ± 0.108 |
| CNN, mean pool | Cab Franc | 0.810 ± 0.026 | 0.863 ± 0.064 |
| CNN, mean pool | Chardonnay | 0.970 ± 0.019 | 0.932 ± 0.067 |
| CNN, mean pool | Vidal | 0.767 ± 0.033 | 0.837 ± 0.076 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 239.6 | 0.0 | 5.8 | 2.6 |
| CNN, mean pool | Cab Franc | 6.0 | 202.6 | 9.8 | 31.6 |
| CNN, mean pool | Chardonnay | 2.0 | 0.8 | 242.4 | 4.8 |
| CNN, mean pool | Vidal | 22.6 | 32.2 | 3.4 | 191.8 |
