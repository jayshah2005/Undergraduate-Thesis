# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.902 [0.891, 0.913] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.988 | 0.911 |
| CNN, mean pool | Cab Franc | 0.832 | 0.897 |
| CNN, mean pool | Chardonnay | 0.992 | 0.958 |
| CNN, mean pool | Vidal | 0.796 | 0.836 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 245 | 0 | 2 | 1 |
| CNN, mean pool | Cab Franc | 0 | 208 | 6 | 36 |
| CNN, mean pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN, mean pool | Vidal | 24 | 24 | 3 | 199 |
