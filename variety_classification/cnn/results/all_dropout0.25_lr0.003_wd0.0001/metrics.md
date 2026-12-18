# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.857 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.958 ± 0.041 | 0.926 ± 0.069 |
| CNN, mean pool | Cab Franc | 0.763 ± 0.071 | 0.836 ± 0.063 |
| CNN, mean pool | Chardonnay | 0.952 ± 0.027 | 0.911 ± 0.029 |
| CNN, mean pool | Vidal | 0.754 ± 0.072 | 0.764 ± 0.095 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 237.6 | 0.0 | 9.0 | 1.4 |
| CNN, mean pool | Cab Franc | 7.0 | 190.8 | 3.0 | 49.2 |
| CNN, mean pool | Chardonnay | 0.8 | 0.2 | 238.0 | 11.0 |
| CNN, mean pool | Vidal | 12.4 | 37.6 | 11.4 | 188.6 |
