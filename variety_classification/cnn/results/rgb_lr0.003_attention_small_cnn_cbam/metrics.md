# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.895 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.903 ± 0.045 | 0.956 ± 0.012 |
| CNN + CBAM, attention pool | Cab Franc | 0.889 ± 0.038 | 0.871 ± 0.042 |
| CNN + CBAM, attention pool | Chardonnay | 0.952 ± 0.013 | 0.924 ± 0.030 |
| CNN + CBAM, attention pool | Vidal | 0.837 ± 0.046 | 0.839 ± 0.045 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 224.0 | 3.4 | 5.4 | 15.2 |
| CNN + CBAM, attention pool | Cab Franc | 3.4 | 222.2 | 6.2 | 18.2 |
| CNN + CBAM, attention pool | Chardonnay | 3.6 | 0.8 | 238.0 | 7.6 |
| CNN + CBAM, attention pool | Vidal | 3.2 | 29.4 | 8.2 | 209.2 |
