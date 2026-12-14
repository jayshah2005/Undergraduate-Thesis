# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.911 [0.900, 0.921] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.992 | 1.000 |
| CNN + CBAM, mean pool | Cab Franc | 0.836 | 0.833 |
| CNN + CBAM, mean pool | Chardonnay | 0.996 | 0.980 |
| CNN + CBAM, mean pool | Vidal | 0.820 | 0.830 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 246 | 0 | 0 | 2 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 209 | 2 | 39 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + CBAM, mean pool | Vidal | 0 | 42 | 3 | 205 |
