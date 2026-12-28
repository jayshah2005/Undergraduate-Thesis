# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.905 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.906 ± 0.024 | 0.961 ± 0.029 |
| CNN + CBAM, attention pool | Cab Franc | 0.896 ± 0.018 | 0.876 ± 0.014 |
| CNN + CBAM, attention pool | Chardonnay | 0.975 ± 0.007 | 0.924 ± 0.022 |
| CNN + CBAM, attention pool | Vidal | 0.841 ± 0.035 | 0.861 ± 0.010 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 224.8 | 1.4 | 8.2 | 13.6 |
| CNN + CBAM, attention pool | Cab Franc | 3.8 | 224.0 | 6.0 | 16.2 |
| CNN + CBAM, attention pool | Chardonnay | 0.8 | 1.4 | 243.8 | 4.0 |
| CNN + CBAM, attention pool | Vidal | 4.8 | 29.0 | 6.0 | 210.2 |
