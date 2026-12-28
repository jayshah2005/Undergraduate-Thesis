# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.907 ± 0.007 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.919 ± 0.022 | 0.938 ± 0.024 |
| CNN + ECA, mean pool | Cab Franc | 0.916 ± 0.022 | 0.900 ± 0.024 |
| CNN + ECA, mean pool | Chardonnay | 0.966 ± 0.018 | 0.911 ± 0.032 |
| CNN + ECA, mean pool | Vidal | 0.828 ± 0.015 | 0.881 ± 0.016 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 227.8 | 2.0 | 6.2 | 12.0 |
| CNN + ECA, mean pool | Cab Franc | 4.8 | 229.0 | 6.0 | 10.2 |
| CNN + ECA, mean pool | Chardonnay | 2.4 | 0.2 | 241.6 | 5.8 |
| CNN + ECA, mean pool | Vidal | 8.0 | 23.4 | 11.6 | 207.0 |
