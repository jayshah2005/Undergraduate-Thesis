# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.904 [0.893, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.972 | 0.945 |
| CNN + CBAM, attention pool | Cab Franc | 0.864 | 0.850 |
| CNN + CBAM, attention pool | Chardonnay | 0.996 | 0.969 |
| CNN + CBAM, attention pool | Vidal | 0.784 | 0.845 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 241 | 0 | 3 | 4 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 216 | 3 | 31 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + CBAM, attention pool | Vidal | 14 | 38 | 2 | 196 |
