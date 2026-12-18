# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.887 ± 0.031 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.936 ± 0.072 | 0.938 ± 0.043 |
| CNN + CBAM, attention pool | Cab Franc | 0.821 ± 0.043 | 0.870 ± 0.063 |
| CNN + CBAM, attention pool | Chardonnay | 0.984 ± 0.013 | 0.921 ± 0.056 |
| CNN + CBAM, attention pool | Vidal | 0.806 ± 0.043 | 0.821 ± 0.038 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 232.2 | 1.0 | 11.0 | 3.8 |
| CNN + CBAM, attention pool | Cab Franc | 4.0 | 205.2 | 4.0 | 36.8 |
| CNN + CBAM, attention pool | Chardonnay | 0.0 | 0.4 | 246.0 | 3.6 |
| CNN + CBAM, attention pool | Vidal | 11.6 | 30.0 | 6.8 | 201.6 |
