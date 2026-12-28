# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.909 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.934 ± 0.016 | 0.965 ± 0.012 |
| CNN + CBAM, mean pool | Cab Franc | 0.910 ± 0.015 | 0.870 ± 0.030 |
| CNN + CBAM, mean pool | Chardonnay | 0.973 ± 0.012 | 0.918 ± 0.024 |
| CNN + CBAM, mean pool | Vidal | 0.820 ± 0.055 | 0.886 ± 0.035 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 231.6 | 1.6 | 6.4 | 8.4 |
| CNN + CBAM, mean pool | Cab Franc | 3.6 | 227.6 | 6.2 | 12.6 |
| CNN + CBAM, mean pool | Chardonnay | 1.4 | 0.2 | 243.2 | 5.2 |
| CNN + CBAM, mean pool | Vidal | 3.4 | 32.4 | 9.2 | 205.0 |
