# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.924 [0.915, 0.933] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 1.000 | 0.992 |
| CNN + CBAM, mean pool | Cab Franc | 0.916 | 0.830 |
| CNN + CBAM, mean pool | Chardonnay | 0.996 | 0.969 |
| CNN + CBAM, mean pool | Vidal | 0.784 | 0.912 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 248 | 0 | 0 | 0 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 229 | 3 | 18 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + CBAM, mean pool | Vidal | 2 | 47 | 5 | 196 |
