# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.905 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.912 ± 0.034 | 0.936 ± 0.016 |
| CNN + CBAM, attention pool | Cab Franc | 0.895 ± 0.022 | 0.898 ± 0.040 |
| CNN + CBAM, attention pool | Chardonnay | 0.957 ± 0.018 | 0.931 ± 0.018 |
| CNN + CBAM, attention pool | Vidal | 0.856 ± 0.033 | 0.859 ± 0.034 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 226.2 | 3.0 | 3.6 | 15.2 |
| CNN + CBAM, attention pool | Cab Franc | 5.2 | 223.8 | 6.4 | 14.6 |
| CNN + CBAM, attention pool | Chardonnay | 3.6 | 1.6 | 239.2 | 5.6 |
| CNN + CBAM, attention pool | Vidal | 6.8 | 21.2 | 8.0 | 214.0 |
