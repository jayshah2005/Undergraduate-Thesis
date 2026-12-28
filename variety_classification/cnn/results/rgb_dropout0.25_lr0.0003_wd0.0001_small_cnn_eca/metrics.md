# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.900 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.943 ± 0.020 | 0.902 ± 0.051 |
| CNN + ECA, mean pool | Cab Franc | 0.880 ± 0.017 | 0.893 ± 0.049 |
| CNN + ECA, mean pool | Chardonnay | 0.974 ± 0.008 | 0.930 ± 0.020 |
| CNN + ECA, mean pool | Vidal | 0.805 ± 0.041 | 0.879 ± 0.027 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 233.8 | 1.6 | 4.0 | 8.6 |
| CNN + ECA, mean pool | Cab Franc | 7.0 | 220.0 | 7.4 | 15.6 |
| CNN + ECA, mean pool | Chardonnay | 3.0 | 0.0 | 243.4 | 3.6 |
| CNN + ECA, mean pool | Vidal | 16.4 | 25.4 | 7.0 | 201.2 |
