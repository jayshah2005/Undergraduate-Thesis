# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.903 [0.893, 0.912] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.988 | 0.972 |
| CNN + CBAM, attention pool | Cab Franc | 0.836 | 0.823 |
| CNN + CBAM, attention pool | Chardonnay | 0.996 | 0.984 |
| CNN + CBAM, attention pool | Vidal | 0.792 | 0.828 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 245 | 0 | 1 | 2 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 209 | 3 | 38 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + CBAM, attention pool | Vidal | 7 | 45 | 0 | 198 |
