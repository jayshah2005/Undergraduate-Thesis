# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.868 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.930 ± 0.043 | 0.932 ± 0.056 |
| CNN + ECA, mean pool | Cab Franc | 0.822 ± 0.086 | 0.776 ± 0.047 |
| CNN + ECA, mean pool | Chardonnay | 0.946 ± 0.061 | 0.946 ± 0.050 |
| CNN + ECA, mean pool | Vidal | 0.776 ± 0.014 | 0.833 ± 0.058 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 230.6 | 6.2 | 5.4 | 5.8 |
| CNN + ECA, mean pool | Cab Franc | 10.8 | 205.4 | 4.2 | 29.6 |
| CNN + ECA, mean pool | Chardonnay | 0.8 | 8.2 | 236.6 | 4.4 |
| CNN + ECA, mean pool | Vidal | 5.8 | 45.2 | 5.0 | 194.0 |
