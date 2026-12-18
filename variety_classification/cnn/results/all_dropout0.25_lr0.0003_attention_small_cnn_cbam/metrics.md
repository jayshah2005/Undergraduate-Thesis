# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.889 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.948 ± 0.036 | 0.931 ± 0.075 |
| CNN + CBAM, attention pool | Cab Franc | 0.844 ± 0.046 | 0.869 ± 0.075 |
| CNN + CBAM, attention pool | Chardonnay | 0.969 ± 0.025 | 0.959 ± 0.032 |
| CNN + CBAM, attention pool | Vidal | 0.794 ± 0.009 | 0.809 ± 0.066 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 235.0 | 0.8 | 5.0 | 7.2 |
| CNN + CBAM, attention pool | Cab Franc | 2.2 | 211.0 | 2.8 | 34.0 |
| CNN + CBAM, attention pool | Chardonnay | 0.0 | 1.0 | 242.2 | 6.8 |
| CNN + CBAM, attention pool | Vidal | 16.6 | 32.0 | 2.8 | 198.6 |
