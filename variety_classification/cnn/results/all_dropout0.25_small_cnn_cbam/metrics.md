# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.903 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.948 ± 0.040 | 0.961 ± 0.040 |
| CNN + CBAM, mean pool | Cab Franc | 0.889 ± 0.070 | 0.867 ± 0.099 |
| CNN + CBAM, mean pool | Chardonnay | 0.960 ± 0.072 | 0.938 ± 0.064 |
| CNN + CBAM, mean pool | Vidal | 0.816 ± 0.051 | 0.868 ± 0.034 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 235.0 | 0.4 | 0.4 | 12.2 |
| CNN + CBAM, mean pool | Cab Franc | 2.2 | 222.2 | 8.4 | 17.2 |
| CNN + CBAM, mean pool | Chardonnay | 0.0 | 8.2 | 240.0 | 1.8 |
| CNN + CBAM, mean pool | Vidal | 8.0 | 29.6 | 8.4 | 204.0 |
