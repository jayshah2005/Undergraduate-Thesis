# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.902 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.977 ± 0.016 | 0.920 ± 0.042 |
| CNN + CBAM, attention pool | Cab Franc | 0.859 ± 0.038 | 0.869 ± 0.054 |
| CNN + CBAM, attention pool | Chardonnay | 0.990 ± 0.005 | 0.953 ± 0.021 |
| CNN + CBAM, attention pool | Vidal | 0.784 ± 0.026 | 0.867 ± 0.048 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 242.2 | 0.8 | 2.0 | 3.0 |
| CNN + CBAM, attention pool | Cab Franc | 5.0 | 214.8 | 5.0 | 25.2 |
| CNN + CBAM, attention pool | Chardonnay | 0.0 | 0.2 | 247.6 | 2.2 |
| CNN + CBAM, attention pool | Vidal | 16.6 | 32.2 | 5.2 | 196.0 |
