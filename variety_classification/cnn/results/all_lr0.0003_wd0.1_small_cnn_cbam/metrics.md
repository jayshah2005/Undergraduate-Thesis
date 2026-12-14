# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.906 [0.896, 0.916] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.992 | 0.988 |
| CNN + CBAM, mean pool | Cab Franc | 0.852 | 0.819 |
| CNN + CBAM, mean pool | Chardonnay | 0.980 | 0.996 |
| CNN + CBAM, mean pool | Vidal | 0.800 | 0.823 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 246 | 0 | 1 | 1 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 213 | 0 | 37 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 245 | 5 |
| CNN + CBAM, mean pool | Vidal | 3 | 47 | 0 | 200 |
