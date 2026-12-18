# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.863 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.973 ± 0.018 | 0.850 ± 0.123 |
| CNN + ECA, mean pool | Cab Franc | 0.767 ± 0.057 | 0.907 ± 0.094 |
| CNN + ECA, mean pool | Chardonnay | 0.932 ± 0.046 | 0.966 ± 0.033 |
| CNN + ECA, mean pool | Vidal | 0.779 ± 0.026 | 0.783 ± 0.103 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 241.2 | 0.2 | 0.2 | 6.4 |
| CNN + ECA, mean pool | Cab Franc | 11.0 | 191.8 | 4.8 | 42.4 |
| CNN + ECA, mean pool | Chardonnay | 6.2 | 1.6 | 233.0 | 9.2 |
| CNN + ECA, mean pool | Vidal | 30.8 | 20.8 | 3.6 | 194.8 |
