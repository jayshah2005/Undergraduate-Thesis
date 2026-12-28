# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.896 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.898 ± 0.024 | 0.960 ± 0.021 |
| CNN + CBAM, attention pool | Cab Franc | 0.881 ± 0.016 | 0.872 ± 0.025 |
| CNN + CBAM, attention pool | Chardonnay | 0.977 ± 0.005 | 0.903 ± 0.024 |
| CNN + CBAM, attention pool | Vidal | 0.830 ± 0.020 | 0.855 ± 0.016 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 222.8 | 3.8 | 9.6 | 11.8 |
| CNN + CBAM, attention pool | Cab Franc | 3.6 | 220.2 | 6.4 | 19.8 |
| CNN + CBAM, attention pool | Chardonnay | 2.0 | 0.2 | 244.2 | 3.6 |
| CNN + CBAM, attention pool | Vidal | 3.6 | 28.6 | 10.4 | 207.4 |
