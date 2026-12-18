# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.873 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.919 ± 0.044 | 0.896 ± 0.080 |
| CNN + ECA, attention pool | Cab Franc | 0.848 ± 0.058 | 0.843 ± 0.072 |
| CNN + ECA, attention pool | Chardonnay | 0.953 ± 0.081 | 0.930 ± 0.033 |
| CNN + ECA, attention pool | Vidal | 0.773 ± 0.028 | 0.836 ± 0.052 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 228.0 | 0.2 | 13.0 | 6.8 |
| CNN + ECA, attention pool | Cab Franc | 5.6 | 212.0 | 4.2 | 28.2 |
| CNN + ECA, attention pool | Chardonnay | 1.0 | 7.4 | 238.2 | 3.4 |
| CNN + ECA, attention pool | Vidal | 22.2 | 33.8 | 0.8 | 193.2 |
