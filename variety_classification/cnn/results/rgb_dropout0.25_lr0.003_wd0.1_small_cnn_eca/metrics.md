# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.895 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.915 ± 0.029 | 0.942 ± 0.023 |
| CNN + ECA, mean pool | Cab Franc | 0.888 ± 0.032 | 0.890 ± 0.032 |
| CNN + ECA, mean pool | Chardonnay | 0.958 ± 0.013 | 0.908 ± 0.024 |
| CNN + ECA, mean pool | Vidal | 0.819 ± 0.028 | 0.845 ± 0.036 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 227.0 | 1.8 | 6.0 | 13.2 |
| CNN + ECA, mean pool | Cab Franc | 3.6 | 222.0 | 8.0 | 16.4 |
| CNN + ECA, mean pool | Chardonnay | 1.4 | 0.6 | 239.6 | 8.4 |
| CNN + ECA, mean pool | Vidal | 9.2 | 25.6 | 10.4 | 204.8 |
