# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.882 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.927 ± 0.032 | 0.900 ± 0.029 |
| CNN + ECA, attention pool | Cab Franc | 0.867 ± 0.015 | 0.894 ± 0.027 |
| CNN + ECA, attention pool | Chardonnay | 0.936 ± 0.030 | 0.887 ± 0.035 |
| CNN + ECA, attention pool | Vidal | 0.799 ± 0.038 | 0.848 ± 0.012 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 230.0 | 1.2 | 10.0 | 6.8 |
| CNN + ECA, attention pool | Cab Franc | 3.2 | 216.8 | 10.0 | 20.0 |
| CNN + ECA, attention pool | Chardonnay | 7.0 | 0.0 | 234.0 | 9.0 |
| CNN + ECA, attention pool | Vidal | 15.4 | 24.8 | 10.0 | 199.8 |
