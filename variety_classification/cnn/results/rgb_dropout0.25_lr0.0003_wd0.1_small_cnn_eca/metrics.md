# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.896 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.923 ± 0.023 | 0.911 ± 0.016 |
| CNN + ECA, mean pool | Cab Franc | 0.875 ± 0.010 | 0.889 ± 0.047 |
| CNN + ECA, mean pool | Chardonnay | 0.966 ± 0.010 | 0.923 ± 0.013 |
| CNN + ECA, mean pool | Vidal | 0.819 ± 0.052 | 0.859 ± 0.015 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 229.0 | 1.6 | 5.4 | 12.0 |
| CNN + ECA, mean pool | Cab Franc | 7.0 | 218.8 | 8.0 | 16.2 |
| CNN + ECA, mean pool | Chardonnay | 3.2 | 0.0 | 241.4 | 5.4 |
| CNN + ECA, mean pool | Vidal | 12.2 | 26.2 | 6.8 | 204.8 |
