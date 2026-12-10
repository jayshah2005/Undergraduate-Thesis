# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.895 [0.883, 0.906] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.940 | 0.996 |
| CNN, attention pool | Cab Franc | 0.860 | 0.802 |
| CNN, attention pool | Chardonnay | 0.996 | 0.965 |
| CNN, attention pool | Vidal | 0.784 | 0.824 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 233 | 0 | 8 | 7 |
| CNN, attention pool | Cab Franc | 0 | 215 | 1 | 34 |
| CNN, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN, attention pool | Vidal | 1 | 53 | 0 | 196 |
