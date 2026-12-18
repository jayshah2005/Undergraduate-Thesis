# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.897 ± 0.022 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.952 ± 0.033 | 0.949 ± 0.057 |
| CNN + CBAM, mean pool | Cab Franc | 0.834 ± 0.078 | 0.871 ± 0.043 |
| CNN + CBAM, mean pool | Chardonnay | 0.983 ± 0.012 | 0.959 ± 0.026 |
| CNN + CBAM, mean pool | Vidal | 0.819 ± 0.026 | 0.818 ± 0.078 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 236.0 | 0.0 | 6.2 | 5.8 |
| CNN + CBAM, mean pool | Cab Franc | 0.4 | 208.6 | 3.0 | 38.0 |
| CNN + CBAM, mean pool | Chardonnay | 0.0 | 0.4 | 245.8 | 3.8 |
| CNN + CBAM, mean pool | Vidal | 12.6 | 31.2 | 1.4 | 204.8 |
