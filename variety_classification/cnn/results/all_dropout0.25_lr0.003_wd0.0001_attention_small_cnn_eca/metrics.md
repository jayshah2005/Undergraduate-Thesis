# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.867 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.932 ± 0.057 | 0.907 ± 0.068 |
| CNN + ECA, attention pool | Cab Franc | 0.831 ± 0.056 | 0.816 ± 0.045 |
| CNN + ECA, attention pool | Chardonnay | 0.939 ± 0.084 | 0.971 ± 0.038 |
| CNN + ECA, attention pool | Vidal | 0.766 ± 0.032 | 0.794 ± 0.074 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 231.2 | 0.6 | 1.0 | 15.2 |
| CNN + ECA, attention pool | Cab Franc | 3.0 | 207.8 | 4.0 | 35.2 |
| CNN + ECA, attention pool | Chardonnay | 1.0 | 12.6 | 234.8 | 1.6 |
| CNN + ECA, attention pool | Vidal | 21.2 | 34.6 | 2.6 | 191.6 |
