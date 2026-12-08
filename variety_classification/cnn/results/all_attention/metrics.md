# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.885 [0.873, 0.897] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.931 | 0.943 |
| CNN, attention pool | Cab Franc | 0.808 | 0.860 |
| CNN, attention pool | Chardonnay | 0.992 | 0.958 |
| CNN, attention pool | Vidal | 0.808 | 0.780 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 231 | 0 | 9 | 8 |
| CNN, attention pool | Cab Franc | 0 | 202 | 1 | 47 |
| CNN, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN, attention pool | Vidal | 14 | 33 | 1 | 202 |
