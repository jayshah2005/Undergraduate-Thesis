# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.873 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.911 ± 0.053 | 0.887 ± 0.049 |
| CNN, attention pool | Cab Franc | 0.851 ± 0.027 | 0.891 ± 0.027 |
| CNN, attention pool | Chardonnay | 0.918 ± 0.017 | 0.883 ± 0.019 |
| CNN, attention pool | Vidal | 0.814 ± 0.016 | 0.838 ± 0.036 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 226.0 | 1.0 | 11.0 | 10.0 |
| CNN, attention pool | Cab Franc | 6.2 | 212.8 | 10.2 | 20.8 |
| CNN, attention pool | Chardonnay | 11.4 | 0.4 | 229.4 | 8.8 |
| CNN, attention pool | Vidal | 12.2 | 25.0 | 9.4 | 203.4 |
