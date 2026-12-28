# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.889 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.885 ± 0.033 | 0.915 ± 0.019 |
| CNN + CBAM, attention pool | Cab Franc | 0.855 ± 0.015 | 0.904 ± 0.022 |
| CNN + CBAM, attention pool | Chardonnay | 0.958 ± 0.014 | 0.900 ± 0.031 |
| CNN + CBAM, attention pool | Vidal | 0.855 ± 0.039 | 0.839 ± 0.019 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 219.6 | 4.8 | 10.0 | 13.6 |
| CNN + CBAM, attention pool | Cab Franc | 6.8 | 213.8 | 8.8 | 20.6 |
| CNN + CBAM, attention pool | Chardonnay | 2.6 | 0.8 | 239.6 | 7.0 |
| CNN + CBAM, attention pool | Vidal | 11.0 | 17.2 | 8.0 | 213.8 |
