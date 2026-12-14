# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.912 [0.898, 0.926] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.972 | 0.931 |
| CNN, mean pool | Cab Franc | 0.908 | 0.863 |
| CNN, mean pool | Chardonnay | 0.972 | 0.957 |
| CNN, mean pool | Vidal | 0.796 | 0.896 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 241 | 0 | 2 | 5 |
| CNN, mean pool | Cab Franc | 3 | 227 | 6 | 14 |
| CNN, mean pool | Chardonnay | 3 | 0 | 243 | 4 |
| CNN, mean pool | Vidal | 12 | 36 | 3 | 199 |
