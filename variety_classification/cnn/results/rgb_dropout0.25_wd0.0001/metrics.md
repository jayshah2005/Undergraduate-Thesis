# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.897 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.910 ± 0.051 | 0.937 ± 0.017 |
| CNN, mean pool | Cab Franc | 0.905 ± 0.022 | 0.867 ± 0.038 |
| CNN, mean pool | Chardonnay | 0.965 ± 0.010 | 0.914 ± 0.024 |
| CNN, mean pool | Vidal | 0.810 ± 0.037 | 0.873 ± 0.012 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 225.6 | 4.6 | 8.0 | 9.8 |
| CNN, mean pool | Cab Franc | 3.8 | 226.2 | 5.4 | 14.6 |
| CNN, mean pool | Chardonnay | 3.6 | 0.2 | 241.2 | 5.0 |
| CNN, mean pool | Vidal | 7.8 | 30.4 | 9.4 | 202.4 |
