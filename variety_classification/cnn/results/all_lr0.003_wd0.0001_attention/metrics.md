# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.878 [0.865, 0.891] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.899 | 0.996 |
| CNN, attention pool | Cab Franc | 0.840 | 0.805 |
| CNN, attention pool | Chardonnay | 0.988 | 0.950 |
| CNN, attention pool | Vidal | 0.784 | 0.775 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 223 | 1 | 8 | 16 |
| CNN, attention pool | Cab Franc | 0 | 210 | 2 | 38 |
| CNN, attention pool | Chardonnay | 0 | 0 | 247 | 3 |
| CNN, attention pool | Vidal | 1 | 50 | 3 | 196 |
