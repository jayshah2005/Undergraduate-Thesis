# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.885 ± 0.024 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.952 ± 0.038 | 0.950 ± 0.011 |
| CNN + CBAM, attention pool | Cab Franc | 0.826 ± 0.034 | 0.838 ± 0.050 |
| CNN + CBAM, attention pool | Chardonnay | 0.978 ± 0.044 | 0.937 ± 0.078 |
| CNN + CBAM, attention pool | Vidal | 0.785 ± 0.028 | 0.824 ± 0.083 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 236.2 | 0.8 | 5.2 | 5.8 |
| CNN + CBAM, attention pool | Cab Franc | 1.8 | 206.6 | 8.8 | 32.8 |
| CNN + CBAM, attention pool | Chardonnay | 0.0 | 0.6 | 244.6 | 4.8 |
| CNN + CBAM, attention pool | Vidal | 10.6 | 38.8 | 4.4 | 196.2 |
