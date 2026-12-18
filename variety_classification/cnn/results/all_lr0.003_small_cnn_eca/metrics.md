# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.858 ± 0.032 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.917 ± 0.072 | 0.926 ± 0.069 |
| CNN + ECA, mean pool | Cab Franc | 0.826 ± 0.069 | 0.841 ± 0.100 |
| CNN + ECA, mean pool | Chardonnay | 0.950 ± 0.088 | 0.941 ± 0.054 |
| CNN + ECA, mean pool | Vidal | 0.738 ± 0.131 | 0.747 ± 0.069 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 227.4 | 0.0 | 2.8 | 17.8 |
| CNN + ECA, mean pool | Cab Franc | 3.4 | 206.4 | 5.0 | 35.2 |
| CNN + ECA, mean pool | Chardonnay | 0.4 | 0.6 | 237.4 | 11.6 |
| CNN + ECA, mean pool | Vidal | 15.6 | 41.6 | 8.2 | 184.6 |
