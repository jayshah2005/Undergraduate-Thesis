# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.869 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.887 ± 0.038 | 0.881 ± 0.037 |
| CNN + ECA, attention pool | Cab Franc | 0.854 ± 0.035 | 0.881 ± 0.030 |
| CNN + ECA, attention pool | Chardonnay | 0.932 ± 0.017 | 0.880 ± 0.018 |
| CNN + ECA, attention pool | Vidal | 0.804 ± 0.037 | 0.837 ± 0.040 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 220.0 | 0.8 | 16.0 | 11.2 |
| CNN + ECA, attention pool | Cab Franc | 6.2 | 213.4 | 10.8 | 19.6 |
| CNN + ECA, attention pool | Chardonnay | 8.0 | 0.4 | 233.0 | 8.6 |
| CNN + ECA, attention pool | Vidal | 16.0 | 27.8 | 5.2 | 201.0 |
