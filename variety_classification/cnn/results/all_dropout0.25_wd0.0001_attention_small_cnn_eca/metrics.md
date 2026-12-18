# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.895 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.938 ± 0.042 | 0.956 ± 0.055 |
| CNN + ECA, attention pool | Cab Franc | 0.913 ± 0.086 | 0.813 ± 0.051 |
| CNN + ECA, attention pool | Chardonnay | 0.970 ± 0.035 | 0.957 ± 0.036 |
| CNN + ECA, attention pool | Vidal | 0.759 ± 0.028 | 0.876 ± 0.079 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 232.6 | 0.8 | 6.8 | 7.8 |
| CNN + ECA, attention pool | Cab Franc | 0.8 | 228.2 | 1.8 | 19.2 |
| CNN + ECA, attention pool | Chardonnay | 0.4 | 5.8 | 242.4 | 1.4 |
| CNN + ECA, attention pool | Vidal | 10.4 | 47.0 | 2.8 | 189.8 |
