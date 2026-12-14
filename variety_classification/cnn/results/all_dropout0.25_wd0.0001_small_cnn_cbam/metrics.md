# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.912 [0.901, 0.923] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.980 | 0.976 |
| CNN + CBAM, mean pool | Cab Franc | 0.852 | 0.852 |
| CNN + CBAM, mean pool | Chardonnay | 0.988 | 0.996 |
| CNN + CBAM, mean pool | Vidal | 0.828 | 0.825 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 243 | 0 | 0 | 5 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 213 | 1 | 36 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 247 | 3 |
| CNN + CBAM, mean pool | Vidal | 6 | 37 | 0 | 207 |
