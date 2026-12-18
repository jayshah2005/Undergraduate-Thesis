# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.857 ± 0.029 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.913 ± 0.063 | 0.925 ± 0.076 |
| CNN + ECA, mean pool | Cab Franc | 0.782 ± 0.064 | 0.878 ± 0.074 |
| CNN + ECA, mean pool | Chardonnay | 0.940 ± 0.080 | 0.898 ± 0.067 |
| CNN + ECA, mean pool | Vidal | 0.791 ± 0.063 | 0.762 ± 0.088 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 226.4 | 0.4 | 7.8 | 13.4 |
| CNN + ECA, mean pool | Cab Franc | 0.8 | 195.6 | 13.4 | 40.2 |
| CNN + ECA, mean pool | Chardonnay | 0.0 | 1.8 | 235.0 | 13.2 |
| CNN + ECA, mean pool | Vidal | 18.4 | 27.0 | 6.8 | 197.8 |
