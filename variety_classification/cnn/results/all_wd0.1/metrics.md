# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.863 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.895 ± 0.056 | 0.884 ± 0.054 |
| CNN, mean pool | Cab Franc | 0.842 ± 0.059 | 0.850 ± 0.115 |
| CNN, mean pool | Chardonnay | 0.933 ± 0.082 | 0.879 ± 0.043 |
| CNN, mean pool | Vidal | 0.782 ± 0.035 | 0.862 ± 0.044 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 222.0 | 0.4 | 13.0 | 12.6 |
| CNN, mean pool | Cab Franc | 7.2 | 210.6 | 14.6 | 17.6 |
| CNN, mean pool | Chardonnay | 0.4 | 14.6 | 233.2 | 1.8 |
| CNN, mean pool | Vidal | 21.8 | 27.0 | 5.6 | 195.6 |
