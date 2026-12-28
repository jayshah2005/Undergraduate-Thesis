# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.907 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.937 ± 0.030 | 0.939 ± 0.033 |
| CNN + ECA, mean pool | Cab Franc | 0.898 ± 0.021 | 0.893 ± 0.019 |
| CNN + ECA, mean pool | Chardonnay | 0.974 ± 0.008 | 0.913 ± 0.025 |
| CNN + ECA, mean pool | Vidal | 0.818 ± 0.041 | 0.883 ± 0.028 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 232.4 | 0.2 | 4.4 | 11.0 |
| CNN + ECA, mean pool | Cab Franc | 6.6 | 224.6 | 7.4 | 11.4 |
| CNN + ECA, mean pool | Chardonnay | 1.6 | 0.0 | 243.6 | 4.8 |
| CNN + ECA, mean pool | Vidal | 7.0 | 26.8 | 11.6 | 204.6 |
