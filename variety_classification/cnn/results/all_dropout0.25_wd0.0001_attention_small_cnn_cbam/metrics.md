# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.893 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.973 ± 0.020 | 0.919 ± 0.081 |
| CNN + CBAM, attention pool | Cab Franc | 0.864 ± 0.048 | 0.837 ± 0.072 |
| CNN + CBAM, attention pool | Chardonnay | 0.968 ± 0.031 | 0.985 ± 0.009 |
| CNN + CBAM, attention pool | Vidal | 0.766 ± 0.051 | 0.851 ± 0.089 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 241.2 | 0.8 | 1.0 | 5.0 |
| CNN + CBAM, attention pool | Cab Franc | 6.4 | 216.0 | 0.6 | 27.0 |
| CNN + CBAM, attention pool | Chardonnay | 0.6 | 3.0 | 242.0 | 4.4 |
| CNN + CBAM, attention pool | Vidal | 16.2 | 40.2 | 2.0 | 191.6 |
