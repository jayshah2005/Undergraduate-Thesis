# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.889 [0.876, 0.901] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.948 | 0.987 |
| CNN, attention pool | Cab Franc | 0.832 | 0.819 |
| CNN, attention pool | Chardonnay | 0.988 | 0.969 |
| CNN, attention pool | Vidal | 0.788 | 0.785 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 235 | 0 | 3 | 10 |
| CNN, attention pool | Cab Franc | 0 | 208 | 1 | 41 |
| CNN, attention pool | Chardonnay | 0 | 0 | 247 | 3 |
| CNN, attention pool | Vidal | 3 | 46 | 4 | 197 |
