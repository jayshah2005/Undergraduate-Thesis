# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.894 [0.882, 0.906] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.927 | 0.996 |
| CNN, mean pool | Cab Franc | 0.852 | 0.813 |
| CNN, mean pool | Chardonnay | 1.000 | 0.926 |
| CNN, mean pool | Vidal | 0.796 | 0.847 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 230 | 0 | 17 | 1 |
| CNN, mean pool | Cab Franc | 0 | 213 | 2 | 35 |
| CNN, mean pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN, mean pool | Vidal | 1 | 49 | 1 | 199 |
