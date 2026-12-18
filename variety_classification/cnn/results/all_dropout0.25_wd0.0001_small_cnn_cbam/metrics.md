# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.894 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.928 ± 0.069 | 0.946 ± 0.039 |
| CNN + CBAM, mean pool | Cab Franc | 0.827 ± 0.068 | 0.900 ± 0.070 |
| CNN + CBAM, mean pool | Chardonnay | 0.969 ± 0.012 | 0.956 ± 0.035 |
| CNN + CBAM, mean pool | Vidal | 0.850 ± 0.070 | 0.798 ± 0.071 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 230.2 | 0.0 | 0.8 | 17.0 |
| CNN + CBAM, mean pool | Cab Franc | 3.0 | 206.8 | 7.6 | 32.6 |
| CNN + CBAM, mean pool | Chardonnay | 0.0 | 0.6 | 242.2 | 7.2 |
| CNN + CBAM, mean pool | Vidal | 10.2 | 24.0 | 3.2 | 212.6 |
