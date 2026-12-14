# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.899 [0.887, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.956 | 0.988 |
| CNN + CBAM, attention pool | Cab Franc | 0.888 | 0.804 |
| CNN + CBAM, attention pool | Chardonnay | 0.988 | 0.965 |
| CNN + CBAM, attention pool | Vidal | 0.764 | 0.845 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 237 | 0 | 6 | 5 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 222 | 0 | 28 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 1 | 247 | 2 |
| CNN + CBAM, attention pool | Vidal | 3 | 53 | 3 | 191 |
