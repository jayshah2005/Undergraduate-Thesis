# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.914 [0.904, 0.924] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.992 | 0.950 |
| CNN + CBAM, attention pool | Cab Franc | 0.868 | 0.861 |
| CNN + CBAM, attention pool | Chardonnay | 0.996 | 0.980 |
| CNN + CBAM, attention pool | Vidal | 0.800 | 0.858 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 246 | 0 | 0 | 2 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 217 | 3 | 30 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + CBAM, attention pool | Vidal | 13 | 35 | 2 | 200 |
