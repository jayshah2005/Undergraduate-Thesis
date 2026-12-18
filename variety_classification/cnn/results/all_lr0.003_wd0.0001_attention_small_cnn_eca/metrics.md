# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.876 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.965 ± 0.026 | 0.868 ± 0.116 |
| CNN + ECA, attention pool | Cab Franc | 0.788 ± 0.073 | 0.887 ± 0.082 |
| CNN + ECA, attention pool | Chardonnay | 0.948 ± 0.051 | 0.960 ± 0.040 |
| CNN + ECA, attention pool | Vidal | 0.805 ± 0.089 | 0.828 ± 0.081 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 239.4 | 0.2 | 3.6 | 4.8 |
| CNN + ECA, attention pool | Cab Franc | 15.8 | 197.0 | 3.4 | 33.8 |
| CNN + ECA, attention pool | Chardonnay | 4.4 | 1.4 | 237.0 | 7.2 |
| CNN + ECA, attention pool | Vidal | 19.8 | 26.0 | 3.0 | 201.2 |
