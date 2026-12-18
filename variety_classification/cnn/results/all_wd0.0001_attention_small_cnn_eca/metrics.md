# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.877 ± 0.022 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.929 ± 0.057 | 0.945 ± 0.055 |
| CNN + ECA, attention pool | Cab Franc | 0.848 ± 0.070 | 0.817 ± 0.079 |
| CNN + ECA, attention pool | Chardonnay | 0.971 ± 0.030 | 0.954 ± 0.037 |
| CNN + ECA, attention pool | Vidal | 0.758 ± 0.078 | 0.810 ± 0.058 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 230.4 | 1.8 | 5.0 | 10.8 |
| CNN + ECA, attention pool | Cab Franc | 2.6 | 212.0 | 3.2 | 32.2 |
| CNN + ECA, attention pool | Chardonnay | 0.6 | 3.6 | 242.8 | 3.0 |
| CNN + ECA, attention pool | Vidal | 11.4 | 45.2 | 3.8 | 189.6 |
