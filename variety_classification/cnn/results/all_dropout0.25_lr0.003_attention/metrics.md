# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.847 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.918 ± 0.074 | 0.910 ± 0.088 |
| CNN, attention pool | Cab Franc | 0.790 ± 0.039 | 0.804 ± 0.058 |
| CNN, attention pool | Chardonnay | 0.940 ± 0.049 | 0.936 ± 0.047 |
| CNN, attention pool | Vidal | 0.743 ± 0.042 | 0.755 ± 0.037 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 227.6 | 0.2 | 8.8 | 11.4 |
| CNN, attention pool | Cab Franc | 4.8 | 197.4 | 2.4 | 45.4 |
| CNN, attention pool | Chardonnay | 7.0 | 3.8 | 235.0 | 4.2 |
| CNN, attention pool | Vidal | 13.0 | 45.4 | 5.8 | 185.8 |
