# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.928 [0.919, 0.937] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.984 | 1.000 |
| CNN + CBAM, attention pool | Cab Franc | 0.936 | 0.821 |
| CNN + CBAM, attention pool | Chardonnay | 0.996 | 0.992 |
| CNN + CBAM, attention pool | Vidal | 0.796 | 0.913 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 244 | 0 | 1 | 3 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 234 | 1 | 15 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + CBAM, attention pool | Vidal | 0 | 51 | 0 | 199 |
