# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.880 ± 0.035 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.959 ± 0.049 | 0.935 ± 0.025 |
| CNN + ECA, mean pool | Cab Franc | 0.820 ± 0.050 | 0.811 ± 0.049 |
| CNN + ECA, mean pool | Chardonnay | 0.984 ± 0.012 | 0.915 ± 0.040 |
| CNN + ECA, mean pool | Vidal | 0.756 ± 0.050 | 0.861 ± 0.104 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 237.8 | 0.0 | 3.6 | 6.6 |
| CNN + ECA, mean pool | Cab Franc | 1.2 | 205.0 | 19.6 | 24.2 |
| CNN + ECA, mean pool | Chardonnay | 1.4 | 1.2 | 246.0 | 1.4 |
| CNN + ECA, mean pool | Vidal | 14.0 | 46.8 | 0.2 | 189.0 |
