# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.891 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.960 ± 0.036 | 0.956 ± 0.041 |
| CNN + ECA, mean pool | Cab Franc | 0.853 ± 0.076 | 0.828 ± 0.077 |
| CNN + ECA, mean pool | Chardonnay | 0.943 ± 0.072 | 0.956 ± 0.038 |
| CNN + ECA, mean pool | Vidal | 0.807 ± 0.063 | 0.849 ± 0.082 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 238.2 | 0.4 | 1.4 | 8.0 |
| CNN + ECA, mean pool | Cab Franc | 3.2 | 213.2 | 6.2 | 27.4 |
| CNN + ECA, mean pool | Chardonnay | 0.6 | 10.2 | 235.8 | 3.4 |
| CNN + ECA, mean pool | Vidal | 7.8 | 36.8 | 3.6 | 201.8 |
