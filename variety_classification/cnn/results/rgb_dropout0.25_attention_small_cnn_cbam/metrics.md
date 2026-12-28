# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.908 ± 0.006 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.930 ± 0.016 | 0.942 ± 0.010 |
| CNN + CBAM, attention pool | Cab Franc | 0.880 ± 0.015 | 0.895 ± 0.020 |
| CNN + CBAM, attention pool | Chardonnay | 0.964 ± 0.013 | 0.933 ± 0.025 |
| CNN + CBAM, attention pool | Vidal | 0.858 ± 0.037 | 0.863 ± 0.025 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 230.6 | 3.4 | 3.8 | 10.2 |
| CNN + CBAM, attention pool | Cab Franc | 5.2 | 220.0 | 6.4 | 18.4 |
| CNN + CBAM, attention pool | Chardonnay | 2.2 | 1.0 | 241.0 | 5.8 |
| CNN + CBAM, attention pool | Vidal | 6.8 | 21.4 | 7.4 | 214.4 |
