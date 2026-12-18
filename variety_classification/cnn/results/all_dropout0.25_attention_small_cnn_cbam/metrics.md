# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.884 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.936 ± 0.075 | 0.952 ± 0.073 |
| CNN + CBAM, attention pool | Cab Franc | 0.838 ± 0.068 | 0.864 ± 0.055 |
| CNN + CBAM, attention pool | Chardonnay | 0.959 ± 0.039 | 0.932 ± 0.067 |
| CNN + CBAM, attention pool | Vidal | 0.802 ± 0.042 | 0.815 ± 0.117 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 232.2 | 0.2 | 3.8 | 11.8 |
| CNN + CBAM, attention pool | Cab Franc | 1.2 | 209.6 | 6.8 | 32.4 |
| CNN + CBAM, attention pool | Chardonnay | 0.8 | 3.2 | 239.8 | 6.2 |
| CNN + CBAM, attention pool | Vidal | 11.4 | 29.6 | 8.4 | 200.6 |
