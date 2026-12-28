# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.890 ± 0.026 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.878 ± 0.068 | 0.914 ± 0.027 |
| CNN + ECA, mean pool | Cab Franc | 0.895 ± 0.019 | 0.877 ± 0.031 |
| CNN + ECA, mean pool | Chardonnay | 0.972 ± 0.004 | 0.897 ± 0.046 |
| CNN + ECA, mean pool | Vidal | 0.816 ± 0.026 | 0.877 ± 0.029 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 217.8 | 1.4 | 18.4 | 10.4 |
| CNN + ECA, mean pool | Cab Franc | 6.0 | 223.8 | 6.0 | 14.2 |
| CNN + ECA, mean pool | Chardonnay | 2.6 | 0.2 | 243.0 | 4.2 |
| CNN + ECA, mean pool | Vidal | 12.0 | 30.0 | 4.0 | 204.0 |
