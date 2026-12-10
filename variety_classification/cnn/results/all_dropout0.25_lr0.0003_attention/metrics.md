# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.894 [0.882, 0.905] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.935 | 0.939 |
| CNN, attention pool | Cab Franc | 0.852 | 0.855 |
| CNN, attention pool | Chardonnay | 0.988 | 0.950 |
| CNN, attention pool | Vidal | 0.800 | 0.826 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 232 | 0 | 11 | 5 |
| CNN, attention pool | Cab Franc | 0 | 213 | 2 | 35 |
| CNN, attention pool | Chardonnay | 0 | 1 | 247 | 2 |
| CNN, attention pool | Vidal | 15 | 35 | 0 | 200 |
