# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.900 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.960 ± 0.022 | 0.941 ± 0.065 |
| CNN + CBAM, attention pool | Cab Franc | 0.851 ± 0.078 | 0.876 ± 0.059 |
| CNN + CBAM, attention pool | Chardonnay | 0.973 ± 0.020 | 0.965 ± 0.024 |
| CNN + CBAM, attention pool | Vidal | 0.816 ± 0.041 | 0.830 ± 0.062 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 238.2 | 0.4 | 4.2 | 5.2 |
| CNN + CBAM, attention pool | Cab Franc | 3.2 | 212.8 | 2.0 | 32.0 |
| CNN + CBAM, attention pool | Chardonnay | 0.2 | 0.6 | 243.2 | 6.0 |
| CNN + CBAM, attention pool | Vidal | 12.6 | 30.6 | 2.8 | 204.0 |
