# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.901 ± 0.005 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.904 ± 0.024 | 0.958 ± 0.016 |
| CNN + CBAM, mean pool | Cab Franc | 0.892 ± 0.023 | 0.878 ± 0.037 |
| CNN + CBAM, mean pool | Chardonnay | 0.965 ± 0.017 | 0.924 ± 0.028 |
| CNN + CBAM, mean pool | Vidal | 0.843 ± 0.020 | 0.851 ± 0.019 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 224.2 | 5.6 | 5.0 | 13.2 |
| CNN + CBAM, mean pool | Cab Franc | 3.8 | 223.0 | 6.2 | 17.0 |
| CNN + CBAM, mean pool | Chardonnay | 1.8 | 0.2 | 241.2 | 6.8 |
| CNN + CBAM, mean pool | Vidal | 4.4 | 25.8 | 9.0 | 210.8 |
