# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.909 [0.899, 0.919] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.988 | 0.851 |
| CNN + CBAM, mean pool | Cab Franc | 0.876 | 0.890 |
| CNN + CBAM, mean pool | Chardonnay | 0.988 | 0.992 |
| CNN + CBAM, mean pool | Vidal | 0.784 | 0.912 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 245 | 0 | 0 | 3 |
| CNN + CBAM, mean pool | Cab Franc | 18 | 219 | 0 | 13 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 247 | 3 |
| CNN + CBAM, mean pool | Vidal | 25 | 27 | 2 | 196 |
