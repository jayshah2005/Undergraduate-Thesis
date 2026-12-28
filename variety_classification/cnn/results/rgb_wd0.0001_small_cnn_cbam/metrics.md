# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.912 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.914 ± 0.032 | 0.971 ± 0.022 |
| CNN + CBAM, mean pool | Cab Franc | 0.894 ± 0.016 | 0.895 ± 0.019 |
| CNN + CBAM, mean pool | Chardonnay | 0.975 ± 0.005 | 0.920 ± 0.019 |
| CNN + CBAM, mean pool | Vidal | 0.866 ± 0.028 | 0.869 ± 0.037 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 226.6 | 1.2 | 9.4 | 10.8 |
| CNN + CBAM, mean pool | Cab Franc | 3.8 | 223.6 | 5.0 | 17.6 |
| CNN + CBAM, mean pool | Chardonnay | 1.0 | 0.6 | 243.8 | 4.6 |
| CNN + CBAM, mean pool | Vidal | 2.2 | 24.4 | 6.8 | 216.6 |
