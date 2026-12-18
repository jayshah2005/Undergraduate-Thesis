# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.863 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.895 ± 0.066 | 0.953 ± 0.080 |
| CNN + ECA, mean pool | Cab Franc | 0.838 ± 0.065 | 0.820 ± 0.083 |
| CNN + ECA, mean pool | Chardonnay | 0.929 ± 0.060 | 0.916 ± 0.037 |
| CNN + ECA, mean pool | Vidal | 0.790 ± 0.108 | 0.814 ± 0.104 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 222.0 | 4.2 | 12.0 | 9.8 |
| CNN + ECA, mean pool | Cab Franc | 5.2 | 209.6 | 3.6 | 31.6 |
| CNN + ECA, mean pool | Chardonnay | 2.6 | 4.6 | 232.2 | 10.6 |
| CNN + ECA, mean pool | Vidal | 5.6 | 40.8 | 6.0 | 197.6 |
