# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.883 ± 0.008 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.941 ± 0.031 | 0.960 ± 0.043 |
| CNN + CBAM, mean pool | Cab Franc | 0.873 ± 0.056 | 0.834 ± 0.064 |
| CNN + CBAM, mean pool | Chardonnay | 0.946 ± 0.026 | 0.931 ± 0.046 |
| CNN + CBAM, mean pool | Vidal | 0.774 ± 0.051 | 0.829 ± 0.075 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 233.4 | 3.6 | 4.6 | 6.4 |
| CNN + CBAM, mean pool | Cab Franc | 1.4 | 218.2 | 3.0 | 27.4 |
| CNN + CBAM, mean pool | Chardonnay | 0.4 | 4.6 | 236.4 | 8.6 |
| CNN + CBAM, mean pool | Vidal | 8.6 | 37.4 | 10.6 | 193.4 |
