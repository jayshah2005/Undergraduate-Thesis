# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.872 ± 0.040 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.896 ± 0.127 | 0.990 ± 0.018 |
| CNN, mean pool | Cab Franc | 0.866 ± 0.051 | 0.783 ± 0.029 |
| CNN, mean pool | Chardonnay | 0.962 ± 0.035 | 0.923 ± 0.071 |
| CNN, mean pool | Vidal | 0.763 ± 0.023 | 0.817 ± 0.068 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 222.2 | 0.2 | 16.8 | 8.8 |
| CNN, mean pool | Cab Franc | 0.2 | 216.4 | 1.8 | 31.6 |
| CNN, mean pool | Chardonnay | 0.6 | 5.6 | 240.4 | 3.4 |
| CNN, mean pool | Vidal | 1.8 | 54.6 | 2.8 | 190.8 |
