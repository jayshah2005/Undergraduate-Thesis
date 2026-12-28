# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.908 ± 0.008 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.936 ± 0.023 | 0.953 ± 0.016 |
| CNN + CBAM, mean pool | Cab Franc | 0.878 ± 0.042 | 0.886 ± 0.028 |
| CNN + CBAM, mean pool | Chardonnay | 0.974 ± 0.008 | 0.921 ± 0.007 |
| CNN + CBAM, mean pool | Vidal | 0.844 ± 0.037 | 0.874 ± 0.017 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 232.2 | 0.8 | 7.0 | 8.0 |
| CNN + CBAM, mean pool | Cab Franc | 5.4 | 219.6 | 7.2 | 17.8 |
| CNN + CBAM, mean pool | Chardonnay | 1.4 | 0.2 | 243.6 | 4.8 |
| CNN + CBAM, mean pool | Vidal | 4.8 | 27.4 | 6.8 | 211.0 |
