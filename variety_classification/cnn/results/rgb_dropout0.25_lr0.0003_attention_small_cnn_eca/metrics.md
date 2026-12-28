# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.868 ± 0.007 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.907 ± 0.033 | 0.878 ± 0.048 |
| CNN + ECA, attention pool | Cab Franc | 0.856 ± 0.017 | 0.884 ± 0.033 |
| CNN + ECA, attention pool | Chardonnay | 0.942 ± 0.025 | 0.872 ± 0.034 |
| CNN + ECA, attention pool | Vidal | 0.768 ± 0.038 | 0.843 ± 0.015 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 225.0 | 1.8 | 11.6 | 9.6 |
| CNN + ECA, attention pool | Cab Franc | 3.2 | 214.0 | 13.6 | 19.2 |
| CNN + ECA, attention pool | Chardonnay | 7.4 | 0.0 | 235.6 | 7.0 |
| CNN + ECA, attention pool | Vidal | 21.6 | 26.6 | 9.8 | 192.0 |
