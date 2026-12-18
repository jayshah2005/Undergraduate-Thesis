# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.834 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.877 ± 0.065 | 0.880 ± 0.059 |
| CNN, attention pool | Cab Franc | 0.791 ± 0.076 | 0.830 ± 0.068 |
| CNN, attention pool | Chardonnay | 0.893 ± 0.071 | 0.904 ± 0.055 |
| CNN, attention pool | Vidal | 0.775 ± 0.035 | 0.754 ± 0.097 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 217.4 | 0.6 | 18.8 | 11.2 |
| CNN, attention pool | Cab Franc | 6.0 | 197.8 | 1.8 | 44.4 |
| CNN, attention pool | Chardonnay | 0.4 | 15.0 | 223.2 | 11.4 |
| CNN, attention pool | Vidal | 24.4 | 27.6 | 4.2 | 193.8 |
