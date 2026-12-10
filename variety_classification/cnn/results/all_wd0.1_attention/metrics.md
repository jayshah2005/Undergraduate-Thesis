# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.875 [0.862, 0.887] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.895 | 0.996 |
| CNN, attention pool | Cab Franc | 0.812 | 0.809 |
| CNN, attention pool | Chardonnay | 0.988 | 0.946 |
| CNN, attention pool | Vidal | 0.804 | 0.764 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 222 | 0 | 13 | 13 |
| CNN, attention pool | Cab Franc | 0 | 203 | 1 | 46 |
| CNN, attention pool | Chardonnay | 0 | 0 | 247 | 3 |
| CNN, attention pool | Vidal | 1 | 48 | 0 | 201 |
