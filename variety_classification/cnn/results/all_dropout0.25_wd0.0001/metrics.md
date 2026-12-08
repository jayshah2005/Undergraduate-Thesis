# Variety CNN: CNN, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.901 [0.891, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.976 | 0.992 |
| CNN, mean pool | Cab Franc | 0.820 | 0.830 |
| CNN, mean pool | Chardonnay | 0.996 | 0.958 |
| CNN, mean pool | Vidal | 0.812 | 0.822 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 242 | 0 | 2 | 4 |
| CNN, mean pool | Cab Franc | 0 | 205 | 6 | 39 |
| CNN, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN, mean pool | Vidal | 2 | 42 | 3 | 203 |
