# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.903 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.985 ± 0.024 | 0.933 ± 0.049 |
| CNN + CBAM, mean pool | Cab Franc | 0.844 ± 0.053 | 0.874 ± 0.074 |
| CNN + CBAM, mean pool | Chardonnay | 0.989 ± 0.012 | 0.946 ± 0.047 |
| CNN + CBAM, mean pool | Vidal | 0.796 ± 0.047 | 0.870 ± 0.046 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 244.2 | 0.0 | 2.2 | 1.6 |
| CNN + CBAM, mean pool | Cab Franc | 3.6 | 211.0 | 7.8 | 27.6 |
| CNN + CBAM, mean pool | Chardonnay | 1.0 | 0.2 | 247.2 | 1.6 |
| CNN + CBAM, mean pool | Vidal | 13.6 | 32.6 | 4.8 | 199.0 |
