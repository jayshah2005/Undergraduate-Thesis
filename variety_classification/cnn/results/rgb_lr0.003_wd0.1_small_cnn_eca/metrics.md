# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.909 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.948 ± 0.021 | 0.937 ± 0.033 |
| CNN + ECA, mean pool | Cab Franc | 0.887 ± 0.055 | 0.889 ± 0.057 |
| CNN + ECA, mean pool | Chardonnay | 0.959 ± 0.003 | 0.931 ± 0.030 |
| CNN + ECA, mean pool | Vidal | 0.841 ± 0.049 | 0.885 ± 0.044 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 235.2 | 1.4 | 5.6 | 5.8 |
| CNN + ECA, mean pool | Cab Franc | 4.4 | 221.8 | 6.8 | 17.0 |
| CNN + ECA, mean pool | Chardonnay | 4.2 | 0.6 | 239.8 | 5.4 |
| CNN + ECA, mean pool | Vidal | 7.6 | 26.6 | 5.6 | 210.2 |
