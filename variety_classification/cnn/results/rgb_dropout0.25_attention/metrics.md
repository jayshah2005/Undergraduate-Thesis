# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.884 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.911 ± 0.054 | 0.921 ± 0.027 |
| CNN, attention pool | Cab Franc | 0.875 ± 0.022 | 0.860 ± 0.038 |
| CNN, attention pool | Chardonnay | 0.951 ± 0.008 | 0.914 ± 0.018 |
| CNN, attention pool | Vidal | 0.798 ± 0.032 | 0.842 ± 0.028 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 226.0 | 3.2 | 8.0 | 10.8 |
| CNN, attention pool | Cab Franc | 4.6 | 218.8 | 8.6 | 18.0 |
| CNN, attention pool | Chardonnay | 3.0 | 0.2 | 237.8 | 9.0 |
| CNN, attention pool | Vidal | 12.0 | 32.6 | 5.8 | 199.6 |
