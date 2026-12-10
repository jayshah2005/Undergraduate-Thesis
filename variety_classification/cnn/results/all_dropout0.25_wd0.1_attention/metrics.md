# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.900 [0.888, 0.911] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.984 | 0.968 |
| CNN, attention pool | Cab Franc | 0.836 | 0.826 |
| CNN, attention pool | Chardonnay | 0.992 | 0.984 |
| CNN, attention pool | Vidal | 0.788 | 0.817 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 244 | 0 | 1 | 3 |
| CNN, attention pool | Cab Franc | 1 | 209 | 1 | 39 |
| CNN, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN, attention pool | Vidal | 7 | 44 | 2 | 197 |
