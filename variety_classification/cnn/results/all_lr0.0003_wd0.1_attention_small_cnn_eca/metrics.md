# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.869 ± 0.028 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.926 ± 0.033 | 0.898 ± 0.111 |
| CNN + ECA, attention pool | Cab Franc | 0.853 ± 0.079 | 0.834 ± 0.090 |
| CNN + ECA, attention pool | Chardonnay | 0.922 ± 0.069 | 0.952 ± 0.017 |
| CNN + ECA, attention pool | Vidal | 0.776 ± 0.079 | 0.825 ± 0.068 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 229.6 | 0.2 | 9.0 | 9.2 |
| CNN + ECA, attention pool | Cab Franc | 10.2 | 213.2 | 1.4 | 25.2 |
| CNN + ECA, attention pool | Chardonnay | 1.8 | 8.6 | 230.6 | 9.0 |
| CNN + ECA, attention pool | Vidal | 17.6 | 37.2 | 1.2 | 194.0 |
