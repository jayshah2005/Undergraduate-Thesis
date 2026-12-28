# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.912 ± 0.006 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.942 ± 0.011 | 0.961 ± 0.012 |
| CNN + CBAM, mean pool | Cab Franc | 0.878 ± 0.022 | 0.897 ± 0.022 |
| CNN + CBAM, mean pool | Chardonnay | 0.978 ± 0.009 | 0.917 ± 0.024 |
| CNN + CBAM, mean pool | Vidal | 0.850 ± 0.020 | 0.875 ± 0.006 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 233.6 | 0.6 | 6.2 | 7.6 |
| CNN + CBAM, mean pool | Cab Franc | 5.8 | 219.4 | 6.4 | 18.4 |
| CNN + CBAM, mean pool | Chardonnay | 0.8 | 0.2 | 244.6 | 4.4 |
| CNN + CBAM, mean pool | Vidal | 3.0 | 24.6 | 9.8 | 212.6 |
