# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.936 [0.928, 0.943] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.988 | 0.992 |
| CNN + CBAM, mean pool | Cab Franc | 0.964 | 0.843 |
| CNN + CBAM, mean pool | Chardonnay | 0.996 | 0.976 |
| CNN + CBAM, mean pool | Vidal | 0.796 | 0.948 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 245 | 0 | 0 | 3 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 241 | 2 | 7 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + CBAM, mean pool | Vidal | 2 | 45 | 4 | 199 |
