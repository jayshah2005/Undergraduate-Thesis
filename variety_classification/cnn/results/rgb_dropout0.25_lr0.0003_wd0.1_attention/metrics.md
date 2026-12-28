# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, attention pool | 0.867 ± 0.008 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, attention pool | Baco | 0.897 ± 0.047 | 0.895 ± 0.015 |
| CNN, attention pool | Cab Franc | 0.863 ± 0.016 | 0.847 ± 0.017 |
| CNN, attention pool | Chardonnay | 0.922 ± 0.018 | 0.885 ± 0.039 |
| CNN, attention pool | Vidal | 0.785 ± 0.035 | 0.840 ± 0.024 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 222.4 | 4.0 | 13.4 | 8.2 |
| CNN, attention pool | Cab Franc | 4.6 | 215.8 | 9.2 | 20.4 |
| CNN, attention pool | Chardonnay | 10.0 | 0.8 | 230.4 | 8.8 |
| CNN, attention pool | Vidal | 11.6 | 34.4 | 7.8 | 196.2 |
