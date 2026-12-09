# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.896 [0.884, 0.907] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.931 | 0.971 |
| CNN, attention pool | Cab Franc | 0.868 | 0.819 |
| CNN, attention pool | Chardonnay | 1.000 | 0.933 |
| CNN, attention pool | Vidal | 0.784 | 0.863 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 231 | 0 | 12 | 5 |
| CNN, attention pool | Cab Franc | 1 | 217 | 6 | 26 |
| CNN, attention pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN, attention pool | Vidal | 6 | 48 | 0 | 196 |
