# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.900 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.977 ± 0.021 | 0.963 ± 0.058 |
| CNN + CBAM, mean pool | Cab Franc | 0.840 ± 0.038 | 0.854 ± 0.074 |
| CNN + CBAM, mean pool | Chardonnay | 0.983 ± 0.027 | 0.938 ± 0.039 |
| CNN + CBAM, mean pool | Vidal | 0.800 ± 0.039 | 0.851 ± 0.020 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 242.4 | 0.4 | 1.4 | 3.8 |
| CNN + CBAM, mean pool | Cab Franc | 1.0 | 210.0 | 9.8 | 29.2 |
| CNN + CBAM, mean pool | Chardonnay | 0.0 | 2.2 | 245.8 | 2.0 |
| CNN + CBAM, mean pool | Vidal | 9.2 | 35.2 | 5.6 | 200.0 |
