# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.906 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.985 ± 0.008 | 0.961 ± 0.057 |
| CNN + CBAM, mean pool | Cab Franc | 0.887 ± 0.062 | 0.834 ± 0.043 |
| CNN + CBAM, mean pool | Chardonnay | 0.957 ± 0.048 | 0.964 ± 0.045 |
| CNN + CBAM, mean pool | Vidal | 0.797 ± 0.028 | 0.883 ± 0.092 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 244.2 | 0.8 | 1.6 | 1.4 |
| CNN + CBAM, mean pool | Cab Franc | 4.2 | 221.8 | 3.4 | 20.6 |
| CNN + CBAM, mean pool | Chardonnay | 2.4 | 1.4 | 239.2 | 7.0 |
| CNN + CBAM, mean pool | Vidal | 4.2 | 42.2 | 4.4 | 199.2 |
