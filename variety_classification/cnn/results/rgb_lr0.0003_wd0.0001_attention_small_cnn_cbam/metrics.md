# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.896 ± 0.004 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.928 ± 0.028 | 0.963 ± 0.019 |
| CNN + CBAM, attention pool | Cab Franc | 0.866 ± 0.023 | 0.864 ± 0.044 |
| CNN + CBAM, attention pool | Chardonnay | 0.974 ± 0.009 | 0.906 ± 0.027 |
| CNN + CBAM, attention pool | Vidal | 0.818 ± 0.040 | 0.857 ± 0.019 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 230.2 | 3.2 | 6.6 | 8.0 |
| CNN + CBAM, attention pool | Cab Franc | 3.4 | 216.4 | 8.0 | 22.2 |
| CNN + CBAM, attention pool | Chardonnay | 1.8 | 0.6 | 243.6 | 4.0 |
| CNN + CBAM, attention pool | Vidal | 3.6 | 31.0 | 11.0 | 204.4 |
