# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.885 ± 0.023 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.938 ± 0.056 | 0.939 ± 0.040 |
| CNN + CBAM, attention pool | Cab Franc | 0.890 ± 0.066 | 0.825 ± 0.054 |
| CNN + CBAM, attention pool | Chardonnay | 0.951 ± 0.069 | 0.944 ± 0.035 |
| CNN + CBAM, attention pool | Vidal | 0.762 ± 0.029 | 0.850 ± 0.088 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 232.6 | 0.6 | 6.0 | 8.8 |
| CNN + CBAM, attention pool | Cab Franc | 0.8 | 222.6 | 3.4 | 23.2 |
| CNN + CBAM, attention pool | Chardonnay | 0.0 | 9.0 | 237.8 | 3.2 |
| CNN + CBAM, attention pool | Vidal | 14.8 | 39.4 | 5.2 | 190.6 |
