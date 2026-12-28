# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.899 ± 0.023 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.902 ± 0.046 | 0.959 ± 0.016 |
| CNN + CBAM, mean pool | Cab Franc | 0.886 ± 0.024 | 0.892 ± 0.037 |
| CNN + CBAM, mean pool | Chardonnay | 0.973 ± 0.010 | 0.893 ± 0.049 |
| CNN + CBAM, mean pool | Vidal | 0.836 ± 0.050 | 0.860 ± 0.021 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 223.8 | 2.4 | 10.8 | 11.0 |
| CNN + CBAM, mean pool | Cab Franc | 5.0 | 221.4 | 5.6 | 18.0 |
| CNN + CBAM, mean pool | Chardonnay | 1.4 | 0.4 | 243.2 | 5.0 |
| CNN + CBAM, mean pool | Vidal | 3.2 | 24.4 | 13.4 | 209.0 |
