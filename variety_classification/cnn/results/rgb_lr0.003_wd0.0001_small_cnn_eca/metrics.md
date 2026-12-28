# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.917 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.961 ± 0.029 | 0.942 ± 0.044 |
| CNN + ECA, mean pool | Cab Franc | 0.916 ± 0.008 | 0.905 ± 0.045 |
| CNN + ECA, mean pool | Chardonnay | 0.963 ± 0.015 | 0.919 ± 0.013 |
| CNN + ECA, mean pool | Vidal | 0.830 ± 0.018 | 0.908 ± 0.032 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 238.4 | 1.0 | 3.6 | 5.0 |
| CNN + ECA, mean pool | Cab Franc | 4.4 | 229.0 | 6.4 | 10.2 |
| CNN + ECA, mean pool | Chardonnay | 3.0 | 0.2 | 240.8 | 6.0 |
| CNN + ECA, mean pool | Vidal | 7.8 | 23.4 | 11.4 | 207.4 |
