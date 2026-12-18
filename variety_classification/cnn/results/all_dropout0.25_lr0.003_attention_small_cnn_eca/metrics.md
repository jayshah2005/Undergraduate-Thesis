# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.878 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.947 ± 0.044 | 0.887 ± 0.087 |
| CNN + ECA, attention pool | Cab Franc | 0.826 ± 0.043 | 0.848 ± 0.055 |
| CNN + ECA, attention pool | Chardonnay | 0.978 ± 0.029 | 0.958 ± 0.036 |
| CNN + ECA, attention pool | Vidal | 0.762 ± 0.053 | 0.834 ± 0.083 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 234.8 | 0.0 | 2.6 | 10.6 |
| CNN + ECA, attention pool | Cab Franc | 9.4 | 206.4 | 4.8 | 29.4 |
| CNN + ECA, attention pool | Chardonnay | 2.6 | 2.2 | 244.6 | 0.6 |
| CNN + ECA, attention pool | Vidal | 20.8 | 35.2 | 3.6 | 190.4 |
