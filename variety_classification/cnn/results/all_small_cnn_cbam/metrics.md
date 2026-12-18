# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.891 ± 0.032 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.952 ± 0.037 | 0.949 ± 0.043 |
| CNN + CBAM, mean pool | Cab Franc | 0.879 ± 0.070 | 0.844 ± 0.044 |
| CNN + CBAM, mean pool | Chardonnay | 0.943 ± 0.068 | 0.958 ± 0.045 |
| CNN + CBAM, mean pool | Vidal | 0.791 ± 0.028 | 0.830 ± 0.089 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 236.0 | 4.2 | 0.6 | 7.2 |
| CNN + CBAM, mean pool | Cab Franc | 0.8 | 219.8 | 3.6 | 25.8 |
| CNN + CBAM, mean pool | Chardonnay | 1.4 | 2.2 | 235.8 | 10.6 |
| CNN + CBAM, mean pool | Vidal | 11.2 | 34.6 | 6.4 | 197.8 |
