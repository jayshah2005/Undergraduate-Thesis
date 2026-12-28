# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.914 ± 0.007 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.916 ± 0.031 | 0.965 ± 0.017 |
| CNN + CBAM, mean pool | Cab Franc | 0.889 ± 0.028 | 0.904 ± 0.039 |
| CNN + CBAM, mean pool | Chardonnay | 0.984 ± 0.006 | 0.912 ± 0.025 |
| CNN + CBAM, mean pool | Vidal | 0.866 ± 0.037 | 0.880 ± 0.026 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 227.2 | 1.0 | 11.0 | 8.8 |
| CNN + CBAM, mean pool | Cab Franc | 3.6 | 222.2 | 6.8 | 17.4 |
| CNN + CBAM, mean pool | Chardonnay | 0.4 | 0.0 | 246.0 | 3.6 |
| CNN + CBAM, mean pool | Vidal | 4.4 | 23.0 | 6.0 | 216.6 |
