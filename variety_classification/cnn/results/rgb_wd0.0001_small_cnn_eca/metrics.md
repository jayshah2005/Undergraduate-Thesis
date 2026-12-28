# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.898 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.903 ± 0.063 | 0.924 ± 0.026 |
| CNN + ECA, mean pool | Cab Franc | 0.901 ± 0.033 | 0.905 ± 0.045 |
| CNN + ECA, mean pool | Chardonnay | 0.964 ± 0.016 | 0.908 ± 0.024 |
| CNN + ECA, mean pool | Vidal | 0.824 ± 0.069 | 0.860 ± 0.034 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 224.0 | 1.2 | 10.6 | 12.2 |
| CNN + ECA, mean pool | Cab Franc | 4.0 | 225.2 | 5.6 | 15.2 |
| CNN + ECA, mean pool | Chardonnay | 2.2 | 0.0 | 241.0 | 6.8 |
| CNN + ECA, mean pool | Vidal | 12.6 | 23.0 | 8.4 | 206.0 |
