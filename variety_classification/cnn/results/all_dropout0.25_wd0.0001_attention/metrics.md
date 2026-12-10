# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.898 [0.886, 0.909] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.944 | 0.983 |
| CNN, attention pool | Cab Franc | 0.852 | 0.835 |
| CNN, attention pool | Chardonnay | 0.992 | 0.939 |
| CNN, attention pool | Vidal | 0.804 | 0.834 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 234 | 0 | 10 | 4 |
| CNN, attention pool | Cab Franc | 0 | 213 | 3 | 34 |
| CNN, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN, attention pool | Vidal | 4 | 42 | 3 | 201 |
