# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.913 [0.903, 0.923] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 1.000 | 1.000 |
| CNN + CBAM, mean pool | Cab Franc | 0.880 | 0.821 |
| CNN + CBAM, mean pool | Chardonnay | 0.988 | 0.972 |
| CNN + CBAM, mean pool | Vidal | 0.784 | 0.860 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 248 | 0 | 0 | 0 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 220 | 1 | 29 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 247 | 3 |
| CNN + CBAM, mean pool | Vidal | 0 | 48 | 6 | 196 |
