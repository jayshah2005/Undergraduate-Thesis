# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.908 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.927 ± 0.038 | 0.948 ± 0.023 |
| CNN + ECA, mean pool | Cab Franc | 0.917 ± 0.034 | 0.877 ± 0.026 |
| CNN + ECA, mean pool | Chardonnay | 0.959 ± 0.016 | 0.932 ± 0.029 |
| CNN + ECA, mean pool | Vidal | 0.830 ± 0.023 | 0.880 ± 0.048 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 229.8 | 1.8 | 7.0 | 9.4 |
| CNN + ECA, mean pool | Cab Franc | 4.6 | 229.2 | 4.6 | 11.6 |
| CNN + ECA, mean pool | Chardonnay | 2.4 | 0.0 | 239.8 | 7.8 |
| CNN + ECA, mean pool | Vidal | 5.6 | 30.8 | 6.0 | 207.6 |
