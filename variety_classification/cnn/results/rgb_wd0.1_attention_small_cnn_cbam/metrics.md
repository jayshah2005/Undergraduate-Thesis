# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.904 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.910 ± 0.018 | 0.931 ± 0.030 |
| CNN + CBAM, attention pool | Cab Franc | 0.882 ± 0.022 | 0.911 ± 0.040 |
| CNN + CBAM, attention pool | Chardonnay | 0.966 ± 0.009 | 0.919 ± 0.025 |
| CNN + CBAM, attention pool | Vidal | 0.858 ± 0.043 | 0.857 ± 0.018 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 225.8 | 2.2 | 7.0 | 13.0 |
| CNN + CBAM, attention pool | Cab Franc | 6.0 | 220.4 | 5.8 | 17.8 |
| CNN + CBAM, attention pool | Chardonnay | 2.4 | 1.4 | 241.4 | 4.8 |
| CNN + CBAM, attention pool | Vidal | 8.6 | 18.4 | 8.6 | 214.4 |
