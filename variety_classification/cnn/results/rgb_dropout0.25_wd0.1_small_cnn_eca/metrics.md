# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.887 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.905 ± 0.056 | 0.900 ± 0.037 |
| CNN + ECA, mean pool | Cab Franc | 0.902 ± 0.044 | 0.884 ± 0.015 |
| CNN + ECA, mean pool | Chardonnay | 0.968 ± 0.009 | 0.901 ± 0.056 |
| CNN + ECA, mean pool | Vidal | 0.772 ± 0.029 | 0.863 ± 0.034 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 224.4 | 0.0 | 10.2 | 13.4 |
| CNN + ECA, mean pool | Cab Franc | 5.6 | 225.6 | 6.8 | 12.0 |
| CNN + ECA, mean pool | Chardonnay | 2.6 | 0.0 | 242.0 | 5.4 |
| CNN + ECA, mean pool | Vidal | 16.8 | 29.6 | 10.6 | 193.0 |
