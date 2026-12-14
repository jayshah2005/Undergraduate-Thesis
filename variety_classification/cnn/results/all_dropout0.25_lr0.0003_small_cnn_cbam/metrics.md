# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.915 [0.906, 0.924] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 1.000 | 1.000 |
| CNN + CBAM, mean pool | Cab Franc | 0.872 | 0.810 |
| CNN + CBAM, mean pool | Chardonnay | 0.992 | 1.000 |
| CNN + CBAM, mean pool | Vidal | 0.796 | 0.854 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 248 | 0 | 0 | 0 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 218 | 0 | 32 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN + CBAM, mean pool | Vidal | 0 | 51 | 0 | 199 |
