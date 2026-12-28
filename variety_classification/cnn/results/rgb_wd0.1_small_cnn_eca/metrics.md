# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.893 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.905 ± 0.020 | 0.928 ± 0.009 |
| CNN + ECA, mean pool | Cab Franc | 0.870 ± 0.015 | 0.887 ± 0.035 |
| CNN + ECA, mean pool | Chardonnay | 0.956 ± 0.011 | 0.908 ± 0.017 |
| CNN + ECA, mean pool | Vidal | 0.841 ± 0.046 | 0.852 ± 0.023 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 224.4 | 1.4 | 9.4 | 12.8 |
| CNN + ECA, mean pool | Cab Franc | 6.6 | 217.6 | 9.8 | 16.0 |
| CNN + ECA, mean pool | Chardonnay | 3.0 | 0.0 | 239.0 | 8.0 |
| CNN + ECA, mean pool | Vidal | 7.8 | 26.8 | 5.2 | 210.2 |
