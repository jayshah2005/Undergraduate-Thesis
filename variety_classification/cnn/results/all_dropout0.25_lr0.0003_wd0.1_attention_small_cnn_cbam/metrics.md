# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.895 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.966 ± 0.024 | 0.930 ± 0.061 |
| CNN + CBAM, attention pool | Cab Franc | 0.836 ± 0.050 | 0.886 ± 0.072 |
| CNN + CBAM, attention pool | Chardonnay | 0.978 ± 0.023 | 0.947 ± 0.048 |
| CNN + CBAM, attention pool | Vidal | 0.800 ± 0.024 | 0.823 ± 0.047 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 239.6 | 0.2 | 3.8 | 4.4 |
| CNN + CBAM, attention pool | Cab Franc | 2.4 | 209.0 | 4.0 | 34.6 |
| CNN + CBAM, attention pool | Chardonnay | 0.4 | 0.6 | 244.4 | 4.6 |
| CNN + CBAM, attention pool | Vidal | 16.0 | 27.6 | 6.4 | 200.0 |
