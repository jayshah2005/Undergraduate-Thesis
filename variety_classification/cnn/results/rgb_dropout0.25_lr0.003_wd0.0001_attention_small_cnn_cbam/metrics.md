# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.901 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.923 ± 0.037 | 0.941 ± 0.021 |
| CNN + CBAM, attention pool | Cab Franc | 0.875 ± 0.021 | 0.897 ± 0.032 |
| CNN + CBAM, attention pool | Chardonnay | 0.958 ± 0.008 | 0.936 ± 0.033 |
| CNN + CBAM, attention pool | Vidal | 0.848 ± 0.036 | 0.834 ± 0.032 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 228.8 | 2.6 | 2.8 | 13.8 |
| CNN + CBAM, attention pool | Cab Franc | 5.4 | 218.8 | 4.4 | 21.4 |
| CNN + CBAM, attention pool | Chardonnay | 2.2 | 1.0 | 239.6 | 7.2 |
| CNN + CBAM, attention pool | Vidal | 7.0 | 21.6 | 9.4 | 212.0 |
