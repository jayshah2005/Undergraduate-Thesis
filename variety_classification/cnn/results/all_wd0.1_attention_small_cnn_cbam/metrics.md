# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.884 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.942 ± 0.023 | 0.919 ± 0.059 |
| CNN + CBAM, attention pool | Cab Franc | 0.857 ± 0.043 | 0.853 ± 0.053 |
| CNN + CBAM, attention pool | Chardonnay | 0.970 ± 0.020 | 0.950 ± 0.030 |
| CNN + CBAM, attention pool | Vidal | 0.769 ± 0.056 | 0.820 ± 0.046 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 233.6 | 2.6 | 4.0 | 7.8 |
| CNN + CBAM, attention pool | Cab Franc | 3.4 | 214.2 | 2.2 | 30.2 |
| CNN + CBAM, attention pool | Chardonnay | 0.4 | 1.8 | 242.6 | 5.2 |
| CNN + CBAM, attention pool | Vidal | 17.6 | 33.4 | 6.8 | 192.2 |
