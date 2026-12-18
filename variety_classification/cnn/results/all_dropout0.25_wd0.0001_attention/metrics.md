# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.870 ± 0.005 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.906 ± 0.045 | 0.929 ± 0.093 |
| CNN, attention pool | Cab Franc | 0.812 ± 0.054 | 0.828 ± 0.081 |
| CNN, attention pool | Chardonnay | 0.981 ± 0.014 | 0.923 ± 0.058 |
| CNN, attention pool | Vidal | 0.782 ± 0.013 | 0.822 ± 0.074 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 224.6 | 7.8 | 8.4 | 7.2 |
| CNN, attention pool | Cab Franc | 4.6 | 203.0 | 7.8 | 34.6 |
| CNN, attention pool | Chardonnay | 0.8 | 2.0 | 245.2 | 2.0 |
| CNN, attention pool | Vidal | 14.2 | 35.0 | 5.2 | 195.6 |
