# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.864 ± 0.007 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.916 ± 0.043 | 0.876 ± 0.039 |
| CNN + ECA, attention pool | Cab Franc | 0.864 ± 0.032 | 0.868 ± 0.027 |
| CNN + ECA, attention pool | Chardonnay | 0.937 ± 0.023 | 0.873 ± 0.041 |
| CNN + ECA, attention pool | Vidal | 0.741 ± 0.041 | 0.843 ± 0.029 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 227.2 | 0.8 | 11.6 | 8.4 |
| CNN + ECA, attention pool | Cab Franc | 3.0 | 216.0 | 12.8 | 18.2 |
| CNN + ECA, attention pool | Chardonnay | 7.6 | 0.0 | 234.2 | 8.2 |
| CNN + ECA, attention pool | Vidal | 22.4 | 32.2 | 10.2 | 185.2 |
