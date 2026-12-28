# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.902 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.926 ± 0.015 | 0.919 ± 0.018 |
| CNN + CBAM, attention pool | Cab Franc | 0.884 ± 0.019 | 0.900 ± 0.037 |
| CNN + CBAM, attention pool | Chardonnay | 0.954 ± 0.013 | 0.925 ± 0.030 |
| CNN + CBAM, attention pool | Vidal | 0.843 ± 0.021 | 0.863 ± 0.011 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 229.6 | 4.0 | 5.0 | 9.4 |
| CNN + CBAM, attention pool | Cab Franc | 6.4 | 221.0 | 5.6 | 17.0 |
| CNN + CBAM, attention pool | Chardonnay | 4.0 | 0.6 | 238.4 | 7.0 |
| CNN + CBAM, attention pool | Vidal | 10.0 | 20.2 | 9.0 | 210.8 |
