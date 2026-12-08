# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.925 [0.915, 0.934] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.992 | 0.969 |
| CNN + CBAM, mean pool | Cab Franc | 0.924 | 0.843 |
| CNN + CBAM, mean pool | Chardonnay | 0.992 | 0.996 |
| CNN + CBAM, mean pool | Vidal | 0.792 | 0.896 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 246 | 0 | 0 | 2 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 231 | 0 | 19 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN + CBAM, mean pool | Vidal | 8 | 43 | 1 | 198 |
