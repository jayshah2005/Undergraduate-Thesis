# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.872 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.964 ± 0.024 | 0.956 ± 0.038 |
| CNN + ECA, mean pool | Cab Franc | 0.779 ± 0.098 | 0.802 ± 0.040 |
| CNN + ECA, mean pool | Chardonnay | 0.975 ± 0.024 | 0.884 ± 0.051 |
| CNN + ECA, mean pool | Vidal | 0.770 ± 0.024 | 0.852 ± 0.087 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 239.0 | 0.0 | 5.4 | 3.6 |
| CNN + ECA, mean pool | Cab Franc | 1.0 | 194.8 | 23.2 | 31.0 |
| CNN + ECA, mean pool | Chardonnay | 0.2 | 4.6 | 243.8 | 1.4 |
| CNN + ECA, mean pool | Vidal | 10.2 | 43.4 | 4.0 | 192.4 |
