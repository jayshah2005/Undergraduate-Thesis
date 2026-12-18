# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.901 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.967 ± 0.025 | 0.983 ± 0.032 |
| CNN + CBAM, mean pool | Cab Franc | 0.906 ± 0.059 | 0.810 ± 0.041 |
| CNN + CBAM, mean pool | Chardonnay | 0.963 ± 0.035 | 0.959 ± 0.036 |
| CNN + CBAM, mean pool | Vidal | 0.766 ± 0.024 | 0.867 ± 0.068 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 239.8 | 1.0 | 3.0 | 4.2 |
| CNN + CBAM, mean pool | Cab Franc | 0.4 | 226.6 | 2.4 | 20.6 |
| CNN + CBAM, mean pool | Chardonnay | 0.2 | 3.4 | 240.8 | 5.6 |
| CNN + CBAM, mean pool | Vidal | 4.0 | 49.2 | 5.2 | 191.6 |
