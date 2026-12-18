# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.852 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.953 ± 0.032 | 0.882 ± 0.100 |
| CNN + ECA, attention pool | Cab Franc | 0.851 ± 0.095 | 0.817 ± 0.108 |
| CNN + ECA, attention pool | Chardonnay | 0.940 ± 0.055 | 0.927 ± 0.061 |
| CNN + ECA, attention pool | Vidal | 0.666 ± 0.056 | 0.817 ± 0.082 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 236.4 | 0.8 | 3.8 | 7.0 |
| CNN + ECA, attention pool | Cab Franc | 6.8 | 212.8 | 6.0 | 24.4 |
| CNN + ECA, attention pool | Chardonnay | 2.0 | 5.2 | 235.0 | 7.8 |
| CNN + ECA, attention pool | Vidal | 25.8 | 47.6 | 10.2 | 166.4 |
