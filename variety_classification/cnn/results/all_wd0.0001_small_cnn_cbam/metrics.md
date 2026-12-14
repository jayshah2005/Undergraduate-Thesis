# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.916 [0.906, 0.926] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 1.000 | 1.000 |
| CNN + CBAM, mean pool | Cab Franc | 0.868 | 0.813 |
| CNN + CBAM, mean pool | Chardonnay | 1.000 | 0.988 |
| CNN + CBAM, mean pool | Vidal | 0.796 | 0.865 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 248 | 0 | 0 | 0 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 217 | 2 | 31 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN + CBAM, mean pool | Vidal | 0 | 50 | 1 | 199 |
