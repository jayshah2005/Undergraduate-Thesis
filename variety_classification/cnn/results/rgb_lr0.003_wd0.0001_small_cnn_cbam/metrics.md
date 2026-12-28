# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.901 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.895 ± 0.041 | 0.922 ± 0.043 |
| CNN + CBAM, mean pool | Cab Franc | 0.878 ± 0.028 | 0.923 ± 0.026 |
| CNN + CBAM, mean pool | Chardonnay | 0.965 ± 0.016 | 0.905 ± 0.049 |
| CNN + CBAM, mean pool | Vidal | 0.866 ± 0.016 | 0.864 ± 0.014 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 222.0 | 1.6 | 12.0 | 12.4 |
| CNN + CBAM, mean pool | Cab Franc | 7.0 | 219.6 | 7.4 | 16.0 |
| CNN + CBAM, mean pool | Chardonnay | 2.4 | 0.6 | 241.2 | 5.8 |
| CNN + CBAM, mean pool | Vidal | 10.2 | 16.4 | 6.8 | 216.6 |
