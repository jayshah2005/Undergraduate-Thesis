# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.870 ± 0.038 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.908 ± 0.082 | 0.946 ± 0.031 |
| CNN + CBAM, attention pool | Cab Franc | 0.875 ± 0.040 | 0.789 ± 0.070 |
| CNN + CBAM, attention pool | Chardonnay | 0.973 ± 0.024 | 0.926 ± 0.052 |
| CNN + CBAM, attention pool | Vidal | 0.725 ± 0.070 | 0.835 ± 0.083 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 225.2 | 3.6 | 10.2 | 9.0 |
| CNN + CBAM, attention pool | Cab Franc | 3.8 | 218.8 | 2.4 | 25.0 |
| CNN + CBAM, attention pool | Chardonnay | 1.4 | 2.4 | 243.2 | 3.0 |
| CNN + CBAM, attention pool | Vidal | 7.6 | 53.6 | 7.6 | 181.2 |
