# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.894 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.958 ± 0.024 | 0.950 ± 0.049 |
| CNN, mean pool | Cab Franc | 0.834 ± 0.046 | 0.857 ± 0.064 |
| CNN, mean pool | Chardonnay | 0.974 ± 0.025 | 0.935 ± 0.056 |
| CNN, mean pool | Vidal | 0.810 ± 0.045 | 0.844 ± 0.062 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 237.6 | 0.0 | 3.2 | 7.2 |
| CNN, mean pool | Cab Franc | 2.8 | 208.6 | 11.4 | 27.2 |
| CNN, mean pool | Chardonnay | 0.6 | 1.6 | 243.4 | 4.4 |
| CNN, mean pool | Vidal | 9.6 | 34.8 | 3.0 | 202.6 |
