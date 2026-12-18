# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.876 ± 0.023 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.918 ± 0.062 | 0.946 ± 0.054 |
| CNN + CBAM, attention pool | Cab Franc | 0.826 ± 0.048 | 0.845 ± 0.089 |
| CNN + CBAM, attention pool | Chardonnay | 0.990 ± 0.009 | 0.904 ± 0.044 |
| CNN + CBAM, attention pool | Vidal | 0.769 ± 0.059 | 0.819 ± 0.052 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 227.6 | 4.0 | 6.0 | 10.4 |
| CNN + CBAM, attention pool | Cab Franc | 1.8 | 206.4 | 11.0 | 30.8 |
| CNN + CBAM, attention pool | Chardonnay | 0.0 | 0.6 | 247.6 | 1.8 |
| CNN + CBAM, attention pool | Vidal | 12.0 | 36.0 | 9.8 | 192.2 |
