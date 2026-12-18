# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.880 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.940 ± 0.034 | 0.962 ± 0.031 |
| CNN + CBAM, attention pool | Cab Franc | 0.860 ± 0.053 | 0.810 ± 0.045 |
| CNN + CBAM, attention pool | Chardonnay | 0.969 ± 0.028 | 0.939 ± 0.033 |
| CNN + CBAM, attention pool | Vidal | 0.750 ± 0.030 | 0.813 ± 0.037 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 233.2 | 0.4 | 5.8 | 8.6 |
| CNN + CBAM, attention pool | Cab Franc | 2.0 | 215.0 | 2.4 | 30.6 |
| CNN + CBAM, attention pool | Chardonnay | 0.2 | 3.6 | 242.2 | 4.0 |
| CNN + CBAM, attention pool | Vidal | 7.2 | 47.6 | 7.8 | 187.4 |
