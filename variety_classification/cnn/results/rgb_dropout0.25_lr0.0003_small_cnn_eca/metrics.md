# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.902 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.935 ± 0.013 | 0.916 ± 0.018 |
| CNN + ECA, mean pool | Cab Franc | 0.884 ± 0.030 | 0.898 ± 0.043 |
| CNN + ECA, mean pool | Chardonnay | 0.971 ± 0.006 | 0.922 ± 0.021 |
| CNN + ECA, mean pool | Vidal | 0.816 ± 0.044 | 0.869 ± 0.026 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 232.0 | 0.6 | 4.8 | 10.6 |
| CNN + ECA, mean pool | Cab Franc | 5.8 | 221.0 | 7.8 | 15.4 |
| CNN + ECA, mean pool | Chardonnay | 2.6 | 0.0 | 242.8 | 4.6 |
| CNN + ECA, mean pool | Vidal | 13.0 | 25.0 | 8.0 | 204.0 |
