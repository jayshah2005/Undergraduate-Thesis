# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.916 [0.905, 0.926] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.992 | 0.950 |
| CNN + CBAM, attention pool | Cab Franc | 0.888 | 0.854 |
| CNN + CBAM, attention pool | Chardonnay | 0.992 | 0.992 |
| CNN + CBAM, attention pool | Vidal | 0.792 | 0.865 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 246 | 0 | 1 | 1 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 222 | 0 | 28 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN + CBAM, attention pool | Vidal | 13 | 38 | 1 | 198 |
