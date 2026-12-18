# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.868 ± 0.029 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.956 ± 0.022 | 0.892 ± 0.074 |
| CNN + ECA, mean pool | Cab Franc | 0.845 ± 0.099 | 0.807 ± 0.056 |
| CNN + ECA, mean pool | Chardonnay | 0.926 ± 0.079 | 0.945 ± 0.047 |
| CNN + ECA, mean pool | Vidal | 0.746 ± 0.051 | 0.850 ± 0.076 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 237.2 | 0.4 | 4.8 | 5.6 |
| CNN + ECA, mean pool | Cab Franc | 8.8 | 211.2 | 4.6 | 25.4 |
| CNN + ECA, mean pool | Chardonnay | 5.8 | 9.6 | 231.6 | 3.0 |
| CNN + ECA, mean pool | Vidal | 15.8 | 42.6 | 5.0 | 186.6 |
