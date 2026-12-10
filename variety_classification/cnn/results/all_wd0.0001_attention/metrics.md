# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.885 [0.871, 0.898] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.915 | 0.873 |
| CNN, attention pool | Cab Franc | 0.844 | 0.930 |
| CNN, attention pool | Chardonnay | 0.992 | 0.912 |
| CNN, attention pool | Vidal | 0.788 | 0.824 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 227 | 0 | 6 | 15 |
| CNN, attention pool | Cab Franc | 1 | 211 | 13 | 25 |
| CNN, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN, attention pool | Vidal | 32 | 16 | 5 | 197 |
