# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.910 [0.899, 0.921] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.984 | 0.976 |
| CNN + CBAM, attention pool | Cab Franc | 0.868 | 0.835 |
| CNN + CBAM, attention pool | Chardonnay | 0.980 | 0.988 |
| CNN + CBAM, attention pool | Vidal | 0.808 | 0.842 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 244 | 0 | 1 | 3 |
| CNN + CBAM, attention pool | Cab Franc | 1 | 217 | 2 | 30 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 245 | 5 |
| CNN + CBAM, attention pool | Vidal | 5 | 43 | 0 | 202 |
