# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.868 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.933 ± 0.031 | 0.945 ± 0.025 |
| CNN + ECA, mean pool | Cab Franc | 0.800 ± 0.071 | 0.786 ± 0.057 |
| CNN + ECA, mean pool | Chardonnay | 0.981 ± 0.011 | 0.967 ± 0.017 |
| CNN + ECA, mean pool | Vidal | 0.760 ± 0.043 | 0.785 ± 0.067 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 231.4 | 4.4 | 1.2 | 11.0 |
| CNN + ECA, mean pool | Cab Franc | 6.4 | 200.0 | 5.0 | 38.6 |
| CNN + ECA, mean pool | Chardonnay | 0.0 | 1.2 | 245.2 | 3.6 |
| CNN + ECA, mean pool | Vidal | 7.4 | 50.4 | 2.2 | 190.0 |
