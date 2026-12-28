# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.902 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.929 ± 0.028 | 0.974 ± 0.013 |
| CNN + CBAM, attention pool | Cab Franc | 0.878 ± 0.012 | 0.885 ± 0.030 |
| CNN + CBAM, attention pool | Chardonnay | 0.975 ± 0.004 | 0.904 ± 0.016 |
| CNN + CBAM, attention pool | Vidal | 0.826 ± 0.041 | 0.848 ± 0.036 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 230.4 | 1.4 | 6.2 | 10.0 |
| CNN + CBAM, attention pool | Cab Franc | 2.8 | 219.6 | 5.0 | 22.6 |
| CNN + CBAM, attention pool | Chardonnay | 1.0 | 0.6 | 243.8 | 4.6 |
| CNN + CBAM, attention pool | Vidal | 2.4 | 26.6 | 14.6 | 206.4 |
