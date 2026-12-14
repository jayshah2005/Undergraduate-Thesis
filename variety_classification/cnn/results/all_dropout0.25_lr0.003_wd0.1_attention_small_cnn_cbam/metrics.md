# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.898 [0.885, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.940 | 0.996 |
| CNN + CBAM, attention pool | Cab Franc | 0.900 | 0.789 |
| CNN + CBAM, attention pool | Chardonnay | 0.992 | 0.973 |
| CNN + CBAM, attention pool | Vidal | 0.760 | 0.848 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 233 | 0 | 7 | 8 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 225 | 0 | 25 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 1 | 248 | 1 |
| CNN + CBAM, attention pool | Vidal | 1 | 59 | 0 | 190 |
