# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.885 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.929 ± 0.022 | 0.894 ± 0.017 |
| CNN + ECA, attention pool | Cab Franc | 0.870 ± 0.029 | 0.886 ± 0.021 |
| CNN + ECA, attention pool | Chardonnay | 0.934 ± 0.026 | 0.909 ± 0.011 |
| CNN + ECA, attention pool | Vidal | 0.806 ± 0.031 | 0.849 ± 0.021 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 230.4 | 1.4 | 4.2 | 12.0 |
| CNN + ECA, attention pool | Cab Franc | 4.0 | 217.6 | 12.2 | 16.2 |
| CNN + ECA, attention pool | Chardonnay | 7.8 | 0.8 | 233.6 | 7.8 |
| CNN + ECA, attention pool | Vidal | 15.6 | 25.8 | 7.0 | 201.6 |
