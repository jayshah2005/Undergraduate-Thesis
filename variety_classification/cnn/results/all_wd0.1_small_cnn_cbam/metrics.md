# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.883 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.975 ± 0.028 | 0.929 ± 0.059 |
| CNN + CBAM, mean pool | Cab Franc | 0.844 ± 0.058 | 0.853 ± 0.079 |
| CNN + CBAM, mean pool | Chardonnay | 0.958 ± 0.054 | 0.912 ± 0.069 |
| CNN + CBAM, mean pool | Vidal | 0.755 ± 0.043 | 0.851 ± 0.054 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 241.8 | 0.4 | 0.8 | 5.0 |
| CNN + CBAM, mean pool | Cab Franc | 4.6 | 211.0 | 11.4 | 23.0 |
| CNN + CBAM, mean pool | Chardonnay | 1.6 | 3.2 | 239.6 | 5.6 |
| CNN + CBAM, mean pool | Vidal | 12.8 | 35.6 | 12.8 | 188.8 |
