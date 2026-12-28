# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.903 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.926 ± 0.022 | 0.952 ± 0.035 |
| CNN + CBAM, mean pool | Cab Franc | 0.888 ± 0.023 | 0.888 ± 0.020 |
| CNN + CBAM, mean pool | Chardonnay | 0.962 ± 0.008 | 0.924 ± 0.023 |
| CNN + CBAM, mean pool | Vidal | 0.834 ± 0.041 | 0.848 ± 0.014 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 229.6 | 1.6 | 5.4 | 11.4 |
| CNN + CBAM, mean pool | Cab Franc | 3.4 | 222.0 | 4.8 | 19.8 |
| CNN + CBAM, mean pool | Chardonnay | 2.8 | 0.4 | 240.6 | 6.2 |
| CNN + CBAM, mean pool | Vidal | 5.6 | 26.0 | 9.8 | 208.6 |
