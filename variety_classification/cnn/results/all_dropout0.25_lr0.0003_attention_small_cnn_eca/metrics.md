# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.877 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.885 ± 0.049 | 0.928 ± 0.055 |
| CNN + ECA, attention pool | Cab Franc | 0.848 ± 0.051 | 0.858 ± 0.027 |
| CNN + ECA, attention pool | Chardonnay | 0.983 ± 0.017 | 0.888 ± 0.046 |
| CNN + ECA, attention pool | Vidal | 0.793 ± 0.016 | 0.845 ± 0.064 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 219.4 | 0.4 | 17.8 | 10.4 |
| CNN + ECA, attention pool | Cab Franc | 4.4 | 212.0 | 8.6 | 25.0 |
| CNN + ECA, attention pool | Chardonnay | 0.2 | 1.8 | 245.8 | 2.2 |
| CNN + ECA, attention pool | Vidal | 13.6 | 33.0 | 5.2 | 198.2 |
