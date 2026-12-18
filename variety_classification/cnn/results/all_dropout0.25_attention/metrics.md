# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.874 ± 0.022 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.935 ± 0.029 | 0.909 ± 0.098 |
| CNN, attention pool | Cab Franc | 0.840 ± 0.096 | 0.856 ± 0.072 |
| CNN, attention pool | Chardonnay | 0.983 ± 0.020 | 0.912 ± 0.062 |
| CNN, attention pool | Vidal | 0.738 ± 0.034 | 0.837 ± 0.045 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 232.0 | 0.0 | 5.2 | 10.8 |
| CNN, attention pool | Cab Franc | 5.4 | 210.0 | 11.6 | 23.0 |
| CNN, attention pool | Chardonnay | 0.4 | 1.2 | 245.8 | 2.6 |
| CNN, attention pool | Vidal | 20.2 | 37.4 | 8.0 | 184.4 |
