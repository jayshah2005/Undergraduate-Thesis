# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.884 [0.870, 0.897] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.952 | 0.967 |
| CNN, attention pool | Cab Franc | 0.816 | 0.813 |
| CNN, attention pool | Chardonnay | 0.988 | 0.984 |
| CNN, attention pool | Vidal | 0.780 | 0.774 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 236 | 0 | 2 | 10 |
| CNN, attention pool | Cab Franc | 1 | 204 | 1 | 44 |
| CNN, attention pool | Chardonnay | 0 | 0 | 247 | 3 |
| CNN, attention pool | Vidal | 7 | 47 | 1 | 195 |
