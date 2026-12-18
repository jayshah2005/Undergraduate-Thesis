# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.850 ± 0.029 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.931 ± 0.056 | 0.927 ± 0.070 |
| CNN, mean pool | Cab Franc | 0.742 ± 0.077 | 0.846 ± 0.086 |
| CNN, mean pool | Chardonnay | 0.970 ± 0.023 | 0.947 ± 0.022 |
| CNN, mean pool | Vidal | 0.758 ± 0.037 | 0.710 ± 0.073 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 230.8 | 0.0 | 2.2 | 15.0 |
| CNN, mean pool | Cab Franc | 0.2 | 185.4 | 6.2 | 58.2 |
| CNN, mean pool | Chardonnay | 0.0 | 1.2 | 242.4 | 6.4 |
| CNN, mean pool | Vidal | 19.6 | 35.6 | 5.2 | 189.6 |
