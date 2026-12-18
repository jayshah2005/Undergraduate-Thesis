# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.878 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.951 ± 0.038 | 0.988 ± 0.020 |
| CNN, mean pool | Cab Franc | 0.840 ± 0.073 | 0.789 ± 0.038 |
| CNN, mean pool | Chardonnay | 0.964 ± 0.027 | 0.923 ± 0.050 |
| CNN, mean pool | Vidal | 0.759 ± 0.049 | 0.831 ± 0.065 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 235.8 | 0.0 | 8.6 | 3.6 |
| CNN, mean pool | Cab Franc | 0.2 | 210.0 | 7.2 | 32.6 |
| CNN, mean pool | Chardonnay | 0.6 | 4.2 | 241.0 | 4.2 |
| CNN, mean pool | Vidal | 2.2 | 53.0 | 5.0 | 189.8 |
