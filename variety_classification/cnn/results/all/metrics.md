# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.913 [0.903, 0.922] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.992 | 0.953 |
| CNN, mean pool | Cab Franc | 0.860 | 0.867 |
| CNN, mean pool | Chardonnay | 0.992 | 0.932 |
| CNN, mean pool | Vidal | 0.808 | 0.894 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 246 | 0 | 2 | 0 |
| CNN, mean pool | Cab Franc | 0 | 215 | 13 | 22 |
| CNN, mean pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN, mean pool | Vidal | 12 | 33 | 3 | 202 |
