# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.905 [0.894, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.960 | 0.975 |
| CNN, attention pool | Cab Franc | 0.868 | 0.828 |
| CNN, attention pool | Chardonnay | 0.996 | 0.984 |
| CNN, attention pool | Vidal | 0.796 | 0.833 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 238 | 0 | 3 | 7 |
| CNN, attention pool | Cab Franc | 0 | 217 | 1 | 32 |
| CNN, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN, attention pool | Vidal | 6 | 45 | 0 | 199 |
