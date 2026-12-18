# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.900 ± 0.034 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.924 ± 0.086 | 0.974 ± 0.035 |
| CNN + CBAM, attention pool | Cab Franc | 0.910 ± 0.061 | 0.817 ± 0.050 |
| CNN + CBAM, attention pool | Chardonnay | 0.978 ± 0.019 | 0.972 ± 0.025 |
| CNN + CBAM, attention pool | Vidal | 0.789 ± 0.021 | 0.864 ± 0.100 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 229.2 | 4.8 | 3.4 | 10.6 |
| CNN + CBAM, attention pool | Cab Franc | 0.6 | 227.6 | 1.6 | 20.2 |
| CNN + CBAM, attention pool | Chardonnay | 0.2 | 2.0 | 244.4 | 3.4 |
| CNN + CBAM, attention pool | Vidal | 5.8 | 44.8 | 2.2 | 197.2 |
