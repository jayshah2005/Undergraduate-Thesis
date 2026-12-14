# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.895 [0.882, 0.906] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.960 | 0.992 |
| CNN + CBAM, attention pool | Cab Franc | 0.852 | 0.801 |
| CNN + CBAM, attention pool | Chardonnay | 0.984 | 0.996 |
| CNN + CBAM, attention pool | Vidal | 0.784 | 0.800 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 238 | 1 | 0 | 9 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 213 | 1 | 36 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 246 | 4 |
| CNN + CBAM, attention pool | Vidal | 2 | 52 | 0 | 196 |
