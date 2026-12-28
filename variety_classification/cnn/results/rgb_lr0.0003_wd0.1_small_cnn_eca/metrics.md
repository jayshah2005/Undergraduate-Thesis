# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.875 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.873 ± 0.049 | 0.882 ± 0.039 |
| CNN + ECA, mean pool | Cab Franc | 0.881 ± 0.014 | 0.876 ± 0.029 |
| CNN + ECA, mean pool | Chardonnay | 0.967 ± 0.007 | 0.878 ± 0.042 |
| CNN + ECA, mean pool | Vidal | 0.778 ± 0.032 | 0.866 ± 0.021 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 216.6 | 1.2 | 20.4 | 9.8 |
| CNN + ECA, mean pool | Cab Franc | 6.6 | 220.2 | 8.0 | 15.2 |
| CNN + ECA, mean pool | Chardonnay | 2.8 | 0.0 | 241.8 | 5.4 |
| CNN + ECA, mean pool | Vidal | 20.0 | 30.0 | 5.6 | 194.4 |
