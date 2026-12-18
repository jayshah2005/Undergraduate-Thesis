# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.877 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.887 ± 0.029 | 0.887 ± 0.019 |
| CNN + ECA, attention pool | Cab Franc | 0.879 ± 0.021 | 0.904 ± 0.025 |
| CNN + ECA, attention pool | Chardonnay | 0.934 ± 0.012 | 0.858 ± 0.035 |
| CNN + ECA, attention pool | Vidal | 0.809 ± 0.036 | 0.864 ± 0.021 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 220.0 | 1.0 | 14.8 | 12.2 |
| CNN + ECA, attention pool | Cab Franc | 5.0 | 219.8 | 12.8 | 12.4 |
| CNN + ECA, attention pool | Chardonnay | 8.8 | 0.4 | 233.4 | 7.4 |
| CNN + ECA, attention pool | Vidal | 14.2 | 22.2 | 11.4 | 202.2 |
