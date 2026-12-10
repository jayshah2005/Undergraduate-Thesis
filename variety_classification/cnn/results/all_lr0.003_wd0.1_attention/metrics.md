# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.896 [0.884, 0.908] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.980 | 0.964 |
| CNN, attention pool | Cab Franc | 0.844 | 0.831 |
| CNN, attention pool | Chardonnay | 0.968 | 0.988 |
| CNN, attention pool | Vidal | 0.792 | 0.802 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 243 | 0 | 0 | 5 |
| CNN, attention pool | Cab Franc | 0 | 211 | 1 | 38 |
| CNN, attention pool | Chardonnay | 0 | 2 | 242 | 6 |
| CNN, attention pool | Vidal | 9 | 41 | 2 | 198 |
