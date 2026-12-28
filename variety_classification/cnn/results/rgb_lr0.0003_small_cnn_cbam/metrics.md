# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.913 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.917 ± 0.018 | 0.964 ± 0.016 |
| CNN + CBAM, mean pool | Cab Franc | 0.902 ± 0.024 | 0.901 ± 0.026 |
| CNN + CBAM, mean pool | Chardonnay | 0.974 ± 0.010 | 0.927 ± 0.019 |
| CNN + CBAM, mean pool | Vidal | 0.860 ± 0.030 | 0.867 ± 0.035 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 227.4 | 1.4 | 6.2 | 13.0 |
| CNN + CBAM, mean pool | Cab Franc | 4.2 | 225.6 | 4.2 | 16.0 |
| CNN + CBAM, mean pool | Chardonnay | 1.6 | 0.2 | 243.6 | 4.6 |
| CNN + CBAM, mean pool | Vidal | 2.6 | 23.4 | 9.0 | 215.0 |
