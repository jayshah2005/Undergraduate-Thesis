# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.915 [0.905, 0.925] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.992 | 0.976 |
| CNN + CBAM, attention pool | Cab Franc | 0.856 | 0.853 |
| CNN + CBAM, attention pool | Chardonnay | 0.992 | 0.988 |
| CNN + CBAM, attention pool | Vidal | 0.820 | 0.840 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 246 | 0 | 0 | 2 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 214 | 1 | 35 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN + CBAM, attention pool | Vidal | 6 | 37 | 2 | 205 |
