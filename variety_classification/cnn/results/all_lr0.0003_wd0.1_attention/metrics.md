# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.890 ± 0.007 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.953 ± 0.014 | 0.963 ± 0.031 |
| CNN, attention pool | Cab Franc | 0.858 ± 0.041 | 0.819 ± 0.066 |
| CNN, attention pool | Chardonnay | 0.966 ± 0.038 | 0.958 ± 0.039 |
| CNN, attention pool | Vidal | 0.782 ± 0.042 | 0.831 ± 0.056 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 236.4 | 0.0 | 3.2 | 8.4 |
| CNN, attention pool | Cab Franc | 0.4 | 214.6 | 6.0 | 29.0 |
| CNN, attention pool | Chardonnay | 0.8 | 4.4 | 241.4 | 3.4 |
| CNN, attention pool | Vidal | 8.0 | 44.8 | 1.8 | 195.4 |
