# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.903 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.919 ± 0.042 | 0.940 ± 0.024 |
| CNN + CBAM, attention pool | Cab Franc | 0.886 ± 0.019 | 0.893 ± 0.036 |
| CNN + CBAM, attention pool | Chardonnay | 0.967 ± 0.007 | 0.918 ± 0.018 |
| CNN + CBAM, attention pool | Vidal | 0.838 ± 0.035 | 0.860 ± 0.018 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 228.0 | 3.0 | 6.8 | 10.2 |
| CNN + CBAM, attention pool | Cab Franc | 5.4 | 221.4 | 4.6 | 18.6 |
| CNN + CBAM, attention pool | Chardonnay | 2.4 | 0.4 | 241.8 | 5.4 |
| CNN + CBAM, attention pool | Vidal | 6.8 | 23.4 | 10.2 | 209.6 |
