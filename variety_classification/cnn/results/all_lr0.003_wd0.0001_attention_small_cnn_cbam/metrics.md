# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.926 [0.916, 0.935] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.972 | 0.976 |
| CNN + CBAM, attention pool | Cab Franc | 0.940 | 0.842 |
| CNN + CBAM, attention pool | Chardonnay | 0.996 | 0.973 |
| CNN + CBAM, attention pool | Vidal | 0.796 | 0.921 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 241 | 0 | 4 | 3 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 235 | 2 | 13 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + CBAM, attention pool | Vidal | 6 | 44 | 1 | 199 |
