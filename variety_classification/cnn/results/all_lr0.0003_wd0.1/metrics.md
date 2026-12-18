# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.861 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.942 ± 0.047 | 0.897 ± 0.100 |
| CNN, mean pool | Cab Franc | 0.773 ± 0.069 | 0.849 ± 0.058 |
| CNN, mean pool | Chardonnay | 0.968 ± 0.023 | 0.908 ± 0.045 |
| CNN, mean pool | Vidal | 0.762 ± 0.069 | 0.808 ± 0.072 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 233.6 | 0.2 | 10.2 | 4.0 |
| CNN, mean pool | Cab Franc | 6.4 | 193.2 | 11.2 | 39.2 |
| CNN, mean pool | Chardonnay | 1.8 | 2.0 | 242.0 | 4.2 |
| CNN, mean pool | Vidal | 21.8 | 33.8 | 3.8 | 190.6 |
