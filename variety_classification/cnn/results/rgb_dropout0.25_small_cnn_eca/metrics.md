# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.897 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.929 ± 0.028 | 0.959 ± 0.027 |
| CNN + ECA, mean pool | Cab Franc | 0.899 ± 0.020 | 0.867 ± 0.026 |
| CNN + ECA, mean pool | Chardonnay | 0.956 ± 0.024 | 0.902 ± 0.022 |
| CNN + ECA, mean pool | Vidal | 0.805 ± 0.032 | 0.863 ± 0.026 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 230.4 | 1.0 | 5.8 | 10.8 |
| CNN + ECA, mean pool | Cab Franc | 3.4 | 224.8 | 9.0 | 12.8 |
| CNN + ECA, mean pool | Chardonnay | 2.4 | 0.2 | 239.0 | 8.4 |
| CNN + ECA, mean pool | Vidal | 4.2 | 33.4 | 11.2 | 201.2 |
