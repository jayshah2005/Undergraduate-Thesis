# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.914 [0.905, 0.924] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.996 | 0.972 |
| CNN + CBAM, mean pool | Cab Franc | 0.876 | 0.846 |
| CNN + CBAM, mean pool | Chardonnay | 0.996 | 0.965 |
| CNN + CBAM, mean pool | Vidal | 0.788 | 0.868 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 247 | 0 | 0 | 1 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 219 | 3 | 28 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + CBAM, mean pool | Vidal | 7 | 40 | 6 | 197 |
