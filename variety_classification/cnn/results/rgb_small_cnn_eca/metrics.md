# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.895 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.914 ± 0.038 | 0.946 ± 0.012 |
| CNN + ECA, mean pool | Cab Franc | 0.910 ± 0.012 | 0.869 ± 0.042 |
| CNN + ECA, mean pool | Chardonnay | 0.964 ± 0.012 | 0.909 ± 0.008 |
| CNN + ECA, mean pool | Vidal | 0.793 ± 0.030 | 0.859 ± 0.018 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 226.6 | 3.2 | 5.0 | 13.2 |
| CNN + ECA, mean pool | Cab Franc | 4.8 | 227.6 | 4.6 | 13.0 |
| CNN + ECA, mean pool | Chardonnay | 2.4 | 0.0 | 241.0 | 6.6 |
| CNN + ECA, mean pool | Vidal | 5.8 | 31.4 | 14.6 | 198.2 |
