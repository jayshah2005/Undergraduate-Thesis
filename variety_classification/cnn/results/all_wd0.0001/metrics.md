# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.912 [0.902, 0.922] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.992 | 1.000 |
| CNN, mean pool | Cab Franc | 0.856 | 0.817 |
| CNN, mean pool | Chardonnay | 0.992 | 0.980 |
| CNN, mean pool | Vidal | 0.808 | 0.852 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 246 | 0 | 1 | 1 |
| CNN, mean pool | Cab Franc | 0 | 214 | 4 | 32 |
| CNN, mean pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN, mean pool | Vidal | 0 | 48 | 0 | 202 |
