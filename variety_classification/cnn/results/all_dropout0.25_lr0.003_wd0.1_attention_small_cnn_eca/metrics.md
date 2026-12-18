# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.864 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.929 ± 0.042 | 0.961 ± 0.064 |
| CNN + ECA, attention pool | Cab Franc | 0.804 ± 0.061 | 0.796 ± 0.063 |
| CNN + ECA, attention pool | Chardonnay | 0.952 ± 0.037 | 0.949 ± 0.051 |
| CNN + ECA, attention pool | Vidal | 0.770 ± 0.043 | 0.772 ± 0.087 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 230.4 | 2.0 | 5.8 | 9.8 |
| CNN + ECA, attention pool | Cab Franc | 0.6 | 201.0 | 5.4 | 43.0 |
| CNN + ECA, attention pool | Chardonnay | 0.2 | 4.6 | 238.0 | 7.2 |
| CNN + ECA, attention pool | Vidal | 9.4 | 45.6 | 2.6 | 192.4 |
