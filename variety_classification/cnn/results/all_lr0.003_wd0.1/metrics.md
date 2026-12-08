# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.896 [0.886, 0.906] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.996 | 0.961 |
| CNN, mean pool | Cab Franc | 0.800 | 0.837 |
| CNN, mean pool | Chardonnay | 0.988 | 0.980 |
| CNN, mean pool | Vidal | 0.800 | 0.800 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 247 | 0 | 1 | 0 |
| CNN, mean pool | Cab Franc | 0 | 200 | 3 | 47 |
| CNN, mean pool | Chardonnay | 0 | 0 | 247 | 3 |
| CNN, mean pool | Vidal | 10 | 39 | 1 | 200 |
