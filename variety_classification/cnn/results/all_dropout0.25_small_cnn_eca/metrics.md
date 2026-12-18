# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.887 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.967 ± 0.023 | 0.908 ± 0.110 |
| CNN + ECA, mean pool | Cab Franc | 0.790 ± 0.066 | 0.899 ± 0.065 |
| CNN + ECA, mean pool | Chardonnay | 0.957 ± 0.044 | 0.923 ± 0.063 |
| CNN + ECA, mean pool | Vidal | 0.835 ± 0.080 | 0.852 ± 0.082 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 239.8 | 0.6 | 1.0 | 6.6 |
| CNN + ECA, mean pool | Cab Franc | 10.6 | 197.4 | 15.6 | 26.4 |
| CNN + ECA, mean pool | Chardonnay | 3.4 | 0.4 | 239.2 | 7.0 |
| CNN + ECA, mean pool | Vidal | 13.6 | 22.6 | 5.0 | 208.8 |
