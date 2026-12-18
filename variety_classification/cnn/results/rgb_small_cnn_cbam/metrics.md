# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.903 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.892 ± 0.029 | 0.962 ± 0.019 |
| CNN + CBAM, mean pool | Cab Franc | 0.878 ± 0.017 | 0.880 ± 0.019 |
| CNN + CBAM, mean pool | Chardonnay | 0.978 ± 0.017 | 0.913 ± 0.028 |
| CNN + CBAM, mean pool | Vidal | 0.862 ± 0.026 | 0.862 ± 0.013 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 221.2 | 4.4 | 10.2 | 12.2 |
| CNN + CBAM, mean pool | Cab Franc | 4.6 | 219.6 | 6.8 | 19.0 |
| CNN + CBAM, mean pool | Chardonnay | 1.8 | 0.4 | 244.4 | 3.4 |
| CNN + CBAM, mean pool | Vidal | 2.4 | 25.4 | 6.6 | 215.6 |
