# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.913 [0.902, 0.923] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.988 | 1.000 |
| CNN + CBAM, mean pool | Cab Franc | 0.896 | 0.809 |
| CNN + CBAM, mean pool | Chardonnay | 0.984 | 0.988 |
| CNN + CBAM, mean pool | Vidal | 0.784 | 0.863 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 245 | 0 | 2 | 1 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 224 | 0 | 26 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 246 | 4 |
| CNN + CBAM, mean pool | Vidal | 0 | 53 | 1 | 196 |
