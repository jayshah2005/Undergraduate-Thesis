# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.907 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.917 ± 0.021 | 0.946 ± 0.036 |
| CNN + CBAM, mean pool | Cab Franc | 0.882 ± 0.027 | 0.890 ± 0.026 |
| CNN + CBAM, mean pool | Chardonnay | 0.982 ± 0.005 | 0.939 ± 0.021 |
| CNN + CBAM, mean pool | Vidal | 0.847 ± 0.035 | 0.856 ± 0.036 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 227.4 | 2.0 | 5.4 | 13.2 |
| CNN + CBAM, mean pool | Cab Franc | 6.6 | 220.4 | 3.4 | 19.6 |
| CNN + CBAM, mean pool | Chardonnay | 0.8 | 0.2 | 245.6 | 3.4 |
| CNN + CBAM, mean pool | Vidal | 5.8 | 25.2 | 7.2 | 211.8 |
