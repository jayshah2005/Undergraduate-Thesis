# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.911 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.996 ± 0.003 | 0.956 ± 0.045 |
| CNN + CBAM, mean pool | Cab Franc | 0.870 ± 0.086 | 0.870 ± 0.059 |
| CNN + CBAM, mean pool | Chardonnay | 0.974 ± 0.022 | 0.960 ± 0.038 |
| CNN + CBAM, mean pool | Vidal | 0.803 ± 0.058 | 0.867 ± 0.069 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 247.0 | 0.0 | 0.6 | 0.4 |
| CNN + CBAM, mean pool | Cab Franc | 1.4 | 217.6 | 5.0 | 26.0 |
| CNN + CBAM, mean pool | Chardonnay | 0.0 | 0.2 | 243.4 | 6.4 |
| CNN + CBAM, mean pool | Vidal | 10.4 | 34.0 | 4.8 | 200.8 |
