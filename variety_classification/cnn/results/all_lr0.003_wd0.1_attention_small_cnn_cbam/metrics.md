# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.852 ± 0.035 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.908 ± 0.061 | 0.926 ± 0.056 |
| CNN + CBAM, attention pool | Cab Franc | 0.819 ± 0.063 | 0.793 ± 0.073 |
| CNN + CBAM, attention pool | Chardonnay | 0.937 ± 0.061 | 0.948 ± 0.046 |
| CNN + CBAM, attention pool | Vidal | 0.743 ± 0.077 | 0.760 ± 0.066 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 225.2 | 2.2 | 6.0 | 14.6 |
| CNN + CBAM, attention pool | Cab Franc | 2.6 | 204.8 | 5.0 | 37.6 |
| CNN + CBAM, attention pool | Chardonnay | 0.0 | 8.4 | 234.2 | 7.4 |
| CNN + CBAM, attention pool | Vidal | 15.6 | 46.4 | 2.2 | 185.8 |
