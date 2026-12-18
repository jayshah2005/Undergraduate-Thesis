# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.905 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.896 ± 0.041 | 0.940 ± 0.034 |
| CNN + CBAM, attention pool | Cab Franc | 0.879 ± 0.021 | 0.902 ± 0.039 |
| CNN + CBAM, attention pool | Chardonnay | 0.964 ± 0.004 | 0.931 ± 0.018 |
| CNN + CBAM, attention pool | Vidal | 0.882 ± 0.046 | 0.852 ± 0.022 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 222.2 | 2.6 | 9.4 | 13.8 |
| CNN + CBAM, attention pool | Cab Franc | 6.4 | 219.8 | 5.0 | 18.8 |
| CNN + CBAM, attention pool | Chardonnay | 2.4 | 1.0 | 241.0 | 5.6 |
| CNN + CBAM, attention pool | Vidal | 5.4 | 20.6 | 3.6 | 220.4 |
