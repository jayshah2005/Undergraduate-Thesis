# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.904 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.922 ± 0.029 | 0.972 ± 0.008 |
| CNN + CBAM, attention pool | Cab Franc | 0.869 ± 0.034 | 0.871 ± 0.043 |
| CNN + CBAM, attention pool | Chardonnay | 0.978 ± 0.008 | 0.920 ± 0.011 |
| CNN + CBAM, attention pool | Vidal | 0.850 ± 0.038 | 0.859 ± 0.020 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 228.6 | 3.4 | 5.8 | 10.2 |
| CNN + CBAM, attention pool | Cab Franc | 4.0 | 217.2 | 8.2 | 20.6 |
| CNN + CBAM, attention pool | Chardonnay | 0.8 | 0.6 | 244.4 | 4.2 |
| CNN + CBAM, attention pool | Vidal | 1.8 | 28.6 | 7.2 | 212.4 |
