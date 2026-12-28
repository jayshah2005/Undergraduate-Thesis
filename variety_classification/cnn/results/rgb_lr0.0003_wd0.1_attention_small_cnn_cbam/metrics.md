# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.902 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.923 ± 0.015 | 0.963 ± 0.039 |
| CNN + CBAM, attention pool | Cab Franc | 0.876 ± 0.024 | 0.889 ± 0.036 |
| CNN + CBAM, attention pool | Chardonnay | 0.976 ± 0.008 | 0.895 ± 0.030 |
| CNN + CBAM, attention pool | Vidal | 0.832 ± 0.038 | 0.864 ± 0.022 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 228.8 | 3.0 | 7.0 | 9.2 |
| CNN + CBAM, attention pool | Cab Franc | 4.2 | 219.0 | 7.8 | 19.0 |
| CNN + CBAM, attention pool | Chardonnay | 1.2 | 0.2 | 244.0 | 4.6 |
| CNN + CBAM, attention pool | Vidal | 3.6 | 24.4 | 14.0 | 208.0 |
