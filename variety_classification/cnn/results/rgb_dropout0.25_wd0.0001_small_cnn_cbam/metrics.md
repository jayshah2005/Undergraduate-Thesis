# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.915 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.925 ± 0.025 | 0.961 ± 0.025 |
| CNN + CBAM, mean pool | Cab Franc | 0.905 ± 0.019 | 0.898 ± 0.036 |
| CNN + CBAM, mean pool | Chardonnay | 0.970 ± 0.009 | 0.928 ± 0.034 |
| CNN + CBAM, mean pool | Vidal | 0.860 ± 0.042 | 0.879 ± 0.028 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 229.4 | 2.8 | 5.6 | 10.2 |
| CNN + CBAM, mean pool | Cab Franc | 2.8 | 226.2 | 6.8 | 14.2 |
| CNN + CBAM, mean pool | Chardonnay | 1.4 | 0.4 | 242.6 | 5.6 |
| CNN + CBAM, mean pool | Vidal | 5.2 | 23.0 | 6.8 | 215.0 |
