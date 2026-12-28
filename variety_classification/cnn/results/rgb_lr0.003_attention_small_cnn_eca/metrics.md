# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.888 ± 0.023 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.924 ± 0.018 | 0.919 ± 0.057 |
| CNN + ECA, attention pool | Cab Franc | 0.852 ± 0.031 | 0.893 ± 0.037 |
| CNN + ECA, attention pool | Chardonnay | 0.969 ± 0.018 | 0.896 ± 0.023 |
| CNN + ECA, attention pool | Vidal | 0.809 ± 0.053 | 0.846 ± 0.030 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 229.2 | 1.2 | 4.6 | 13.0 |
| CNN + ECA, attention pool | Cab Franc | 8.0 | 213.0 | 11.4 | 17.6 |
| CNN + ECA, attention pool | Chardonnay | 1.8 | 0.0 | 242.2 | 6.0 |
| CNN + ECA, attention pool | Vidal | 11.0 | 24.6 | 12.2 | 202.2 |
