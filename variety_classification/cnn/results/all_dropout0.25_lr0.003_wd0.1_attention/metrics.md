# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.840 ± 0.042 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.899 ± 0.119 | 0.891 ± 0.046 |
| CNN, attention pool | Cab Franc | 0.802 ± 0.090 | 0.789 ± 0.105 |
| CNN, attention pool | Chardonnay | 0.931 ± 0.077 | 0.952 ± 0.025 |
| CNN, attention pool | Vidal | 0.730 ± 0.056 | 0.755 ± 0.062 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 223.0 | 9.4 | 5.4 | 10.2 |
| CNN, attention pool | Cab Franc | 5.0 | 200.4 | 2.2 | 42.4 |
| CNN, attention pool | Chardonnay | 0.4 | 8.4 | 232.8 | 8.4 |
| CNN, attention pool | Vidal | 22.6 | 41.0 | 4.0 | 182.4 |
