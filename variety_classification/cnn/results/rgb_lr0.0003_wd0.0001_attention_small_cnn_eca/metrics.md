# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.879 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.906 ± 0.029 | 0.904 ± 0.040 |
| CNN + ECA, attention pool | Cab Franc | 0.859 ± 0.037 | 0.882 ± 0.032 |
| CNN + ECA, attention pool | Chardonnay | 0.930 ± 0.017 | 0.895 ± 0.015 |
| CNN + ECA, attention pool | Vidal | 0.822 ± 0.019 | 0.838 ± 0.034 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 224.6 | 1.2 | 13.6 | 8.6 |
| CNN + ECA, attention pool | Cab Franc | 4.4 | 214.8 | 9.0 | 21.8 |
| CNN + ECA, attention pool | Chardonnay | 7.6 | 0.2 | 232.6 | 9.6 |
| CNN + ECA, attention pool | Vidal | 12.2 | 27.4 | 4.8 | 205.6 |
