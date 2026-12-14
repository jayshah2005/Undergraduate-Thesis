# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.912 [0.902, 0.921] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.988 | 0.984 |
| CNN + CBAM, attention pool | Cab Franc | 0.852 | 0.829 |
| CNN + CBAM, attention pool | Chardonnay | 1.000 | 0.984 |
| CNN + CBAM, attention pool | Vidal | 0.808 | 0.849 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 245 | 0 | 1 | 2 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 213 | 3 | 34 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN + CBAM, attention pool | Vidal | 4 | 44 | 0 | 202 |
