# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.931 [0.916, 0.945] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.944 | 0.992 |
| CNN + CBAM, mean pool | Cab Franc | 0.908 | 0.904 |
| CNN + CBAM, mean pool | Chardonnay | 0.984 | 0.953 |
| CNN + CBAM, mean pool | Vidal | 0.888 | 0.877 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 234 | 0 | 6 | 8 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 227 | 3 | 20 |
| CNN + CBAM, mean pool | Chardonnay | 1 | 0 | 246 | 3 |
| CNN + CBAM, mean pool | Vidal | 1 | 24 | 3 | 222 |
