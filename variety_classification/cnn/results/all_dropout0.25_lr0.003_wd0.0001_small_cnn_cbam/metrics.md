# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.895 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.976 ± 0.019 | 0.920 ± 0.044 |
| CNN + CBAM, mean pool | Cab Franc | 0.818 ± 0.064 | 0.875 ± 0.065 |
| CNN + CBAM, mean pool | Chardonnay | 0.989 ± 0.015 | 0.930 ± 0.037 |
| CNN + CBAM, mean pool | Vidal | 0.800 ± 0.070 | 0.862 ± 0.054 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 242.0 | 0.0 | 2.6 | 3.4 |
| CNN + CBAM, mean pool | Cab Franc | 6.6 | 204.4 | 11.4 | 27.6 |
| CNN + CBAM, mean pool | Chardonnay | 0.2 | 0.4 | 247.2 | 2.2 |
| CNN + CBAM, mean pool | Vidal | 14.6 | 30.4 | 5.0 | 200.0 |
