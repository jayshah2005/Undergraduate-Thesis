# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.838 ± 0.041 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.795 ± 0.117 | 0.941 ± 0.074 |
| CNN, attention pool | Cab Franc | 0.793 ± 0.077 | 0.829 ± 0.102 |
| CNN, attention pool | Chardonnay | 0.972 ± 0.014 | 0.892 ± 0.067 |
| CNN, attention pool | Vidal | 0.792 ± 0.028 | 0.742 ± 0.091 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 197.2 | 9.6 | 18.2 | 23.0 |
| CNN, attention pool | Cab Franc | 2.4 | 198.2 | 5.6 | 43.8 |
| CNN, attention pool | Chardonnay | 0.0 | 1.8 | 243.0 | 5.2 |
| CNN, attention pool | Vidal | 12.0 | 33.2 | 6.8 | 198.0 |
