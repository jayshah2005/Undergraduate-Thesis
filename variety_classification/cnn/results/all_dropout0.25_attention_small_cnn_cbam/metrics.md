# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.905 [0.893, 0.916] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.980 | 0.996 |
| CNN + CBAM, attention pool | Cab Franc | 0.836 | 0.833 |
| CNN + CBAM, attention pool | Chardonnay | 0.992 | 0.973 |
| CNN + CBAM, attention pool | Vidal | 0.812 | 0.819 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 243 | 0 | 0 | 5 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 209 | 3 | 38 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN + CBAM, attention pool | Vidal | 1 | 42 | 4 | 203 |
