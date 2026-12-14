# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.916 [0.906, 0.926] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 1.000 | 0.932 |
| CNN + CBAM, mean pool | Cab Franc | 0.856 | 0.863 |
| CNN + CBAM, mean pool | Chardonnay | 0.996 | 0.969 |
| CNN + CBAM, mean pool | Vidal | 0.812 | 0.894 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 248 | 0 | 0 | 0 |
| CNN + CBAM, mean pool | Cab Franc | 8 | 214 | 5 | 23 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + CBAM, mean pool | Vidal | 10 | 34 | 3 | 203 |
