# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.886 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.925 ± 0.053 | 0.913 ± 0.071 |
| CNN + ECA, attention pool | Cab Franc | 0.843 ± 0.040 | 0.857 ± 0.070 |
| CNN + ECA, attention pool | Chardonnay | 0.978 ± 0.018 | 0.953 ± 0.041 |
| CNN + ECA, attention pool | Vidal | 0.797 ± 0.019 | 0.831 ± 0.080 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 229.4 | 1.0 | 6.8 | 10.8 |
| CNN + ECA, attention pool | Cab Franc | 5.6 | 210.8 | 4.8 | 28.8 |
| CNN + ECA, attention pool | Chardonnay | 0.4 | 2.2 | 244.6 | 2.8 |
| CNN + ECA, attention pool | Vidal | 16.8 | 33.2 | 0.8 | 199.2 |
