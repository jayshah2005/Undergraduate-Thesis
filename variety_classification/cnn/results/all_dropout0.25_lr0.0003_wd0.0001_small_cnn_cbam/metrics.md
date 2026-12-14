# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.916 [0.907, 0.925] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 1.000 | 0.965 |
| CNN + CBAM, mean pool | Cab Franc | 0.872 | 0.838 |
| CNN + CBAM, mean pool | Chardonnay | 0.996 | 0.996 |
| CNN + CBAM, mean pool | Vidal | 0.796 | 0.861 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 248 | 0 | 0 | 0 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 218 | 1 | 31 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + CBAM, mean pool | Vidal | 9 | 42 | 0 | 199 |
