# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.865 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.846 ± 0.057 | 0.898 ± 0.055 |
| CNN, attention pool | Cab Franc | 0.853 ± 0.032 | 0.890 ± 0.039 |
| CNN, attention pool | Chardonnay | 0.928 ± 0.015 | 0.864 ± 0.070 |
| CNN, attention pool | Vidal | 0.831 ± 0.035 | 0.823 ± 0.035 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 209.8 | 5.6 | 18.4 | 14.2 |
| CNN, attention pool | Cab Franc | 5.0 | 213.2 | 9.6 | 22.2 |
| CNN, attention pool | Chardonnay | 8.8 | 0.2 | 232.0 | 9.0 |
| CNN, attention pool | Vidal | 11.2 | 21.0 | 10.0 | 207.8 |
