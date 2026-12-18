# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.859 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.940 ± 0.034 | 0.917 ± 0.139 |
| CNN + ECA, mean pool | Cab Franc | 0.814 ± 0.083 | 0.848 ± 0.114 |
| CNN + ECA, mean pool | Chardonnay | 0.889 ± 0.061 | 0.940 ± 0.069 |
| CNN + ECA, mean pool | Vidal | 0.792 ± 0.017 | 0.792 ± 0.109 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 233.2 | 4.6 | 4.2 | 6.0 |
| CNN + ECA, mean pool | Cab Franc | 8.6 | 203.6 | 2.8 | 35.0 |
| CNN + ECA, mean pool | Chardonnay | 6.0 | 7.0 | 222.2 | 14.8 |
| CNN + ECA, mean pool | Vidal | 13.2 | 30.6 | 8.2 | 198.0 |
