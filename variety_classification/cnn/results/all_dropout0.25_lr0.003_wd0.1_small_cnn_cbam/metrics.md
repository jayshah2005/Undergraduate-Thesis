# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.884 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.952 ± 0.033 | 0.987 ± 0.008 |
| CNN + CBAM, mean pool | Cab Franc | 0.831 ± 0.082 | 0.826 ± 0.047 |
| CNN + CBAM, mean pool | Chardonnay | 0.973 ± 0.024 | 0.929 ± 0.059 |
| CNN + CBAM, mean pool | Vidal | 0.778 ± 0.063 | 0.810 ± 0.089 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 236.2 | 0.8 | 3.4 | 7.6 |
| CNN + CBAM, mean pool | Cab Franc | 0.8 | 207.8 | 5.4 | 36.0 |
| CNN + CBAM, mean pool | Chardonnay | 0.0 | 1.4 | 243.2 | 5.4 |
| CNN + CBAM, mean pool | Vidal | 2.2 | 42.8 | 10.4 | 194.6 |
