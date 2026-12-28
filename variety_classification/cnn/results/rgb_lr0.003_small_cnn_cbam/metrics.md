# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.896 ± 0.023 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.892 ± 0.041 | 0.917 ± 0.046 |
| CNN + CBAM, mean pool | Cab Franc | 0.878 ± 0.036 | 0.905 ± 0.027 |
| CNN + CBAM, mean pool | Chardonnay | 0.959 ± 0.012 | 0.923 ± 0.015 |
| CNN + CBAM, mean pool | Vidal | 0.854 ± 0.051 | 0.842 ± 0.045 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 221.2 | 4.0 | 6.8 | 16.0 |
| CNN + CBAM, mean pool | Cab Franc | 6.4 | 219.4 | 7.0 | 17.2 |
| CNN + CBAM, mean pool | Chardonnay | 2.6 | 0.4 | 239.8 | 7.2 |
| CNN + CBAM, mean pool | Vidal | 11.2 | 19.0 | 6.2 | 213.6 |
