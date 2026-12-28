# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.912 ± 0.006 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.913 ± 0.035 | 0.959 ± 0.012 |
| CNN + CBAM, mean pool | Cab Franc | 0.884 ± 0.011 | 0.908 ± 0.012 |
| CNN + CBAM, mean pool | Chardonnay | 0.970 ± 0.004 | 0.930 ± 0.013 |
| CNN + CBAM, mean pool | Vidal | 0.882 ± 0.022 | 0.858 ± 0.020 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 226.4 | 1.4 | 8.0 | 12.2 |
| CNN + CBAM, mean pool | Cab Franc | 4.4 | 221.0 | 5.2 | 19.4 |
| CNN + CBAM, mean pool | Chardonnay | 1.8 | 0.4 | 242.6 | 5.2 |
| CNN + CBAM, mean pool | Vidal | 3.6 | 20.6 | 5.2 | 220.6 |
