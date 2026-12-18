# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.874 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.972 ± 0.009 | 0.832 ± 0.114 |
| CNN + CBAM, mean pool | Cab Franc | 0.822 ± 0.049 | 0.882 ± 0.056 |
| CNN + CBAM, mean pool | Chardonnay | 0.934 ± 0.061 | 0.958 ± 0.019 |
| CNN + CBAM, mean pool | Vidal | 0.769 ± 0.020 | 0.853 ± 0.045 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 241.0 | 0.0 | 2.0 | 5.0 |
| CNN + CBAM, mean pool | Cab Franc | 17.8 | 205.4 | 3.6 | 23.2 |
| CNN + CBAM, mean pool | Chardonnay | 10.0 | 1.0 | 233.4 | 5.6 |
| CNN + CBAM, mean pool | Vidal | 25.2 | 27.8 | 4.8 | 192.2 |
