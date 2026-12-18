# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.871 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.944 ± 0.030 | 0.924 ± 0.074 |
| CNN + ECA, attention pool | Cab Franc | 0.847 ± 0.073 | 0.804 ± 0.106 |
| CNN + ECA, attention pool | Chardonnay | 0.918 ± 0.084 | 0.964 ± 0.033 |
| CNN + ECA, attention pool | Vidal | 0.777 ± 0.041 | 0.823 ± 0.054 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 234.0 | 3.2 | 4.2 | 6.6 |
| CNN + ECA, attention pool | Cab Franc | 3.6 | 211.8 | 1.2 | 33.4 |
| CNN + ECA, attention pool | Chardonnay | 1.6 | 15.8 | 229.6 | 3.0 |
| CNN + ECA, attention pool | Vidal | 15.2 | 36.8 | 3.8 | 194.2 |
