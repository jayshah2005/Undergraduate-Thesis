# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.884 [0.870, 0.897] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.911 | 0.987 |
| CNN, attention pool | Cab Franc | 0.860 | 0.811 |
| CNN, attention pool | Chardonnay | 0.976 | 0.942 |
| CNN, attention pool | Vidal | 0.788 | 0.804 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 226 | 0 | 14 | 8 |
| CNN, attention pool | Cab Franc | 0 | 215 | 1 | 34 |
| CNN, attention pool | Chardonnay | 0 | 0 | 244 | 6 |
| CNN, attention pool | Vidal | 3 | 50 | 0 | 197 |
