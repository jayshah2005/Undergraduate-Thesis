# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.856 ± 0.034 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.941 ± 0.045 | 0.920 ± 0.030 |
| CNN, attention pool | Cab Franc | 0.808 ± 0.095 | 0.833 ± 0.080 |
| CNN, attention pool | Chardonnay | 0.924 ± 0.062 | 0.940 ± 0.053 |
| CNN, attention pool | Vidal | 0.753 ± 0.052 | 0.754 ± 0.098 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 233.4 | 0.2 | 2.6 | 11.8 |
| CNN, attention pool | Cab Franc | 0.8 | 202.0 | 4.4 | 42.8 |
| CNN, attention pool | Chardonnay | 1.6 | 7.4 | 231.0 | 10.0 |
| CNN, attention pool | Vidal | 17.8 | 35.4 | 8.6 | 188.2 |
