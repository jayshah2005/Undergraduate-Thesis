# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.873 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.958 ± 0.043 | 0.971 ± 0.022 |
| CNN + ECA, mean pool | Cab Franc | 0.788 ± 0.023 | 0.795 ± 0.040 |
| CNN + ECA, mean pool | Chardonnay | 0.970 ± 0.029 | 0.927 ± 0.052 |
| CNN + ECA, mean pool | Vidal | 0.774 ± 0.027 | 0.804 ± 0.075 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 237.6 | 0.0 | 4.0 | 6.4 |
| CNN + ECA, mean pool | Cab Franc | 0.4 | 197.0 | 12.8 | 39.8 |
| CNN + ECA, mean pool | Chardonnay | 0.0 | 5.0 | 242.6 | 2.4 |
| CNN + ECA, mean pool | Vidal | 7.0 | 46.2 | 3.2 | 193.6 |
