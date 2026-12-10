# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.883 [0.871, 0.894] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.944 | 0.929 |
| CNN, attention pool | Cab Franc | 0.836 | 0.833 |
| CNN, attention pool | Chardonnay | 0.992 | 0.965 |
| CNN, attention pool | Vidal | 0.760 | 0.798 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 234 | 0 | 8 | 6 |
| CNN, attention pool | Cab Franc | 0 | 209 | 1 | 40 |
| CNN, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN, attention pool | Vidal | 18 | 42 | 0 | 190 |
