# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.901 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.911 ± 0.032 | 0.952 ± 0.026 |
| CNN + CBAM, attention pool | Cab Franc | 0.889 ± 0.007 | 0.882 ± 0.031 |
| CNN + CBAM, attention pool | Chardonnay | 0.971 ± 0.009 | 0.905 ± 0.016 |
| CNN + CBAM, attention pool | Vidal | 0.834 ± 0.044 | 0.870 ± 0.016 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 226.0 | 2.8 | 9.8 | 9.4 |
| CNN + CBAM, attention pool | Cab Franc | 5.8 | 222.2 | 5.0 | 17.0 |
| CNN + CBAM, attention pool | Chardonnay | 1.6 | 0.8 | 242.8 | 4.8 |
| CNN + CBAM, attention pool | Vidal | 4.2 | 26.4 | 10.8 | 208.6 |
