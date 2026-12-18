# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.866 ± 0.024 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.934 ± 0.034 | 0.914 ± 0.048 |
| CNN, attention pool | Cab Franc | 0.802 ± 0.052 | 0.823 ± 0.029 |
| CNN, attention pool | Chardonnay | 0.983 ± 0.018 | 0.935 ± 0.046 |
| CNN, attention pool | Vidal | 0.746 ± 0.038 | 0.790 ± 0.060 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 231.6 | 0.0 | 8.4 | 8.0 |
| CNN, attention pool | Cab Franc | 1.8 | 200.6 | 7.6 | 40.0 |
| CNN, attention pool | Chardonnay | 1.4 | 0.2 | 245.8 | 2.6 |
| CNN, attention pool | Vidal | 19.0 | 43.2 | 1.4 | 186.4 |
