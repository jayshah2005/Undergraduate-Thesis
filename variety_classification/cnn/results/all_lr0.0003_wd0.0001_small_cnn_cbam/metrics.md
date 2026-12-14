# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.907 [0.897, 0.916] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.988 | 0.972 |
| CNN + CBAM, mean pool | Cab Franc | 0.832 | 0.846 |
| CNN + CBAM, mean pool | Chardonnay | 0.988 | 0.992 |
| CNN + CBAM, mean pool | Vidal | 0.820 | 0.817 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 245 | 0 | 2 | 1 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 208 | 0 | 42 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 247 | 3 |
| CNN + CBAM, mean pool | Vidal | 7 | 38 | 0 | 205 |
