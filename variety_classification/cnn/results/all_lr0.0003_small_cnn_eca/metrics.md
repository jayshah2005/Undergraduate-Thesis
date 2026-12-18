# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.869 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.963 ± 0.031 | 0.920 ± 0.058 |
| CNN + ECA, mean pool | Cab Franc | 0.786 ± 0.058 | 0.830 ± 0.066 |
| CNN + ECA, mean pool | Chardonnay | 0.972 ± 0.032 | 0.916 ± 0.061 |
| CNN + ECA, mean pool | Vidal | 0.757 ± 0.051 | 0.816 ± 0.054 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 238.8 | 0.0 | 5.2 | 4.0 |
| CNN + ECA, mean pool | Cab Franc | 3.8 | 196.6 | 13.0 | 36.6 |
| CNN + ECA, mean pool | Chardonnay | 0.6 | 3.2 | 243.0 | 3.2 |
| CNN + ECA, mean pool | Vidal | 16.8 | 38.8 | 5.2 | 189.2 |
