# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.903 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.895 ± 0.040 | 0.930 ± 0.043 |
| CNN + CBAM, attention pool | Cab Franc | 0.900 ± 0.036 | 0.909 ± 0.032 |
| CNN + CBAM, attention pool | Chardonnay | 0.959 ± 0.023 | 0.911 ± 0.027 |
| CNN + CBAM, attention pool | Vidal | 0.857 ± 0.032 | 0.866 ± 0.017 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 222.0 | 3.0 | 10.8 | 12.2 |
| CNN + CBAM, attention pool | Cab Franc | 4.0 | 225.0 | 6.8 | 14.2 |
| CNN + CBAM, attention pool | Chardonnay | 2.4 | 1.0 | 239.8 | 6.8 |
| CNN + CBAM, attention pool | Vidal | 10.8 | 19.0 | 6.0 | 214.2 |
