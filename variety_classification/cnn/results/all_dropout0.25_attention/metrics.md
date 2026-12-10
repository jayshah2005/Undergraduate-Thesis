# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.905 [0.893, 0.916] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.940 | 0.955 |
| CNN, attention pool | Cab Franc | 0.924 | 0.831 |
| CNN, attention pool | Chardonnay | 1.000 | 0.954 |
| CNN, attention pool | Vidal | 0.756 | 0.883 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 233 | 0 | 5 | 10 |
| CNN, attention pool | Cab Franc | 1 | 231 | 3 | 15 |
| CNN, attention pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN, attention pool | Vidal | 10 | 47 | 4 | 189 |
