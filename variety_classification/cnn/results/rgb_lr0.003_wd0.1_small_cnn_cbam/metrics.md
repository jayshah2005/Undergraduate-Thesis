# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.898 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.901 ± 0.046 | 0.900 ± 0.040 |
| CNN + CBAM, mean pool | Cab Franc | 0.862 ± 0.044 | 0.931 ± 0.038 |
| CNN + CBAM, mean pool | Chardonnay | 0.950 ± 0.027 | 0.927 ± 0.036 |
| CNN + CBAM, mean pool | Vidal | 0.880 ± 0.015 | 0.843 ± 0.031 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 223.4 | 1.8 | 7.4 | 15.4 |
| CNN + CBAM, mean pool | Cab Franc | 10.0 | 215.6 | 6.2 | 18.2 |
| CNN + CBAM, mean pool | Chardonnay | 3.8 | 1.0 | 237.6 | 7.6 |
| CNN + CBAM, mean pool | Vidal | 11.0 | 13.6 | 5.4 | 220.0 |
