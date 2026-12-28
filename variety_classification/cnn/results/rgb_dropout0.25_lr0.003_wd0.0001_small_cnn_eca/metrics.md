# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.919 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.948 ± 0.026 | 0.962 ± 0.025 |
| CNN + ECA, mean pool | Cab Franc | 0.914 ± 0.032 | 0.888 ± 0.029 |
| CNN + ECA, mean pool | Chardonnay | 0.975 ± 0.009 | 0.932 ± 0.029 |
| CNN + ECA, mean pool | Vidal | 0.839 ± 0.034 | 0.896 ± 0.023 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 235.2 | 1.8 | 2.6 | 8.4 |
| CNN + ECA, mean pool | Cab Franc | 4.4 | 228.6 | 6.0 | 11.0 |
| CNN + ECA, mean pool | Chardonnay | 1.0 | 0.2 | 243.8 | 5.0 |
| CNN + ECA, mean pool | Vidal | 4.0 | 26.8 | 9.4 | 209.8 |
