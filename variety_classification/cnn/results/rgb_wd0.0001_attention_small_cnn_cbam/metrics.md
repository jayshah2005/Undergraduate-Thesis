# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.900 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.898 ± 0.021 | 0.947 ± 0.023 |
| CNN + CBAM, attention pool | Cab Franc | 0.888 ± 0.033 | 0.876 ± 0.027 |
| CNN + CBAM, attention pool | Chardonnay | 0.971 ± 0.007 | 0.920 ± 0.019 |
| CNN + CBAM, attention pool | Vidal | 0.842 ± 0.050 | 0.859 ± 0.031 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 222.6 | 3.4 | 9.2 | 12.8 |
| CNN + CBAM, attention pool | Cab Franc | 5.0 | 222.0 | 5.0 | 18.0 |
| CNN + CBAM, attention pool | Chardonnay | 2.4 | 0.8 | 242.8 | 4.0 |
| CNN + CBAM, attention pool | Vidal | 5.0 | 27.4 | 7.0 | 210.6 |
