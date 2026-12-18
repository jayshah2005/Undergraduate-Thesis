# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.881 ± 0.027 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.903 ± 0.100 | 0.929 ± 0.059 |
| CNN + CBAM, attention pool | Cab Franc | 0.870 ± 0.062 | 0.846 ± 0.052 |
| CNN + CBAM, attention pool | Chardonnay | 0.975 ± 0.018 | 0.957 ± 0.043 |
| CNN + CBAM, attention pool | Vidal | 0.775 ± 0.064 | 0.807 ± 0.082 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 224.0 | 4.0 | 4.8 | 15.2 |
| CNN + CBAM, attention pool | Cab Franc | 2.4 | 217.4 | 0.6 | 29.6 |
| CNN + CBAM, attention pool | Chardonnay | 0.0 | 1.2 | 243.8 | 5.0 |
| CNN + CBAM, attention pool | Vidal | 15.4 | 34.8 | 6.0 | 193.8 |
