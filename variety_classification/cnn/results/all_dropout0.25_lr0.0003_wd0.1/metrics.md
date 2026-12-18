# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.867 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.923 ± 0.064 | 0.942 ± 0.091 |
| CNN, mean pool | Cab Franc | 0.834 ± 0.064 | 0.801 ± 0.053 |
| CNN, mean pool | Chardonnay | 0.970 ± 0.029 | 0.908 ± 0.036 |
| CNN, mean pool | Vidal | 0.740 ± 0.071 | 0.838 ± 0.087 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 229.0 | 0.2 | 14.2 | 4.6 |
| CNN, mean pool | Cab Franc | 3.2 | 208.6 | 5.6 | 32.6 |
| CNN, mean pool | Chardonnay | 2.2 | 3.8 | 242.6 | 1.4 |
| CNN, mean pool | Vidal | 11.4 | 48.4 | 5.2 | 185.0 |
