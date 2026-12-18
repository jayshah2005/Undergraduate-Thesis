# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.874 ± 0.024 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.954 ± 0.047 | 0.941 ± 0.044 |
| CNN, mean pool | Cab Franc | 0.810 ± 0.060 | 0.819 ± 0.023 |
| CNN, mean pool | Chardonnay | 0.977 ± 0.018 | 0.920 ± 0.073 |
| CNN, mean pool | Vidal | 0.756 ± 0.035 | 0.818 ± 0.055 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 236.6 | 0.2 | 6.6 | 4.6 |
| CNN, mean pool | Cab Franc | 0.6 | 202.6 | 13.0 | 33.8 |
| CNN, mean pool | Chardonnay | 0.2 | 1.6 | 244.2 | 4.0 |
| CNN, mean pool | Vidal | 14.4 | 43.4 | 3.2 | 189.0 |
