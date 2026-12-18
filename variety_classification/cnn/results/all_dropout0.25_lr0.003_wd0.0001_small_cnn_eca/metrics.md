# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.887 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.968 ± 0.032 | 0.936 ± 0.071 |
| CNN + ECA, mean pool | Cab Franc | 0.819 ± 0.078 | 0.861 ± 0.085 |
| CNN + ECA, mean pool | Chardonnay | 0.970 ± 0.034 | 0.937 ± 0.072 |
| CNN + ECA, mean pool | Vidal | 0.791 ± 0.017 | 0.838 ± 0.093 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 240.0 | 1.4 | 1.8 | 4.8 |
| CNN + ECA, mean pool | Cab Franc | 1.8 | 204.8 | 11.8 | 31.6 |
| CNN + ECA, mean pool | Chardonnay | 0.4 | 2.6 | 242.4 | 4.6 |
| CNN + ECA, mean pool | Vidal | 15.6 | 32.2 | 4.4 | 197.8 |
