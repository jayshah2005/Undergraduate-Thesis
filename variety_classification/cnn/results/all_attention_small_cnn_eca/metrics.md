# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.869 ± 0.022 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.914 ± 0.067 | 0.921 ± 0.079 |
| CNN + ECA, attention pool | Cab Franc | 0.886 ± 0.078 | 0.820 ± 0.076 |
| CNN + ECA, attention pool | Chardonnay | 0.929 ± 0.083 | 0.953 ± 0.028 |
| CNN + ECA, attention pool | Vidal | 0.750 ± 0.102 | 0.826 ± 0.112 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 226.6 | 4.2 | 6.0 | 11.2 |
| CNN + ECA, attention pool | Cab Franc | 2.8 | 221.4 | 2.6 | 23.2 |
| CNN + ECA, attention pool | Chardonnay | 1.8 | 6.6 | 232.2 | 9.4 |
| CNN + ECA, attention pool | Vidal | 17.6 | 41.4 | 3.6 | 187.4 |
