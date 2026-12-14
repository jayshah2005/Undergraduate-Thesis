# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.914 [0.905, 0.924] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 1.000 | 0.996 |
| CNN + CBAM, mean pool | Cab Franc | 0.868 | 0.816 |
| CNN + CBAM, mean pool | Chardonnay | 0.988 | 1.000 |
| CNN + CBAM, mean pool | Vidal | 0.800 | 0.847 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 248 | 0 | 0 | 0 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 217 | 0 | 33 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 247 | 3 |
| CNN + CBAM, mean pool | Vidal | 1 | 49 | 0 | 200 |
