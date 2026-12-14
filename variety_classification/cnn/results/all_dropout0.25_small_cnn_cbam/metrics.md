# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.932 [0.923, 0.941] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.988 | 0.996 |
| CNN + CBAM, mean pool | Cab Franc | 0.932 | 0.857 |
| CNN + CBAM, mean pool | Chardonnay | 1.000 | 0.947 |
| CNN + CBAM, mean pool | Vidal | 0.808 | 0.935 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 245 | 0 | 0 | 3 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 233 | 6 | 11 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN + CBAM, mean pool | Vidal | 1 | 39 | 8 | 202 |
