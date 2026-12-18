# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.872 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.960 ± 0.021 | 0.873 ± 0.092 |
| CNN, mean pool | Cab Franc | 0.834 ± 0.073 | 0.843 ± 0.075 |
| CNN, mean pool | Chardonnay | 0.930 ± 0.075 | 0.969 ± 0.013 |
| CNN, mean pool | Vidal | 0.763 ± 0.028 | 0.829 ± 0.096 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 238.2 | 0.6 | 2.2 | 7.0 |
| CNN, mean pool | Cab Franc | 11.2 | 208.4 | 2.2 | 28.2 |
| CNN, mean pool | Chardonnay | 2.8 | 8.2 | 232.6 | 6.4 |
| CNN, mean pool | Vidal | 22.8 | 33.2 | 3.2 | 190.8 |
