# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.902 [0.890, 0.913] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.948 | 0.963 |
| CNN + CBAM, attention pool | Cab Franc | 0.860 | 0.863 |
| CNN + CBAM, attention pool | Chardonnay | 0.996 | 0.926 |
| CNN + CBAM, attention pool | Vidal | 0.804 | 0.852 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 235 | 1 | 5 | 7 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 215 | 8 | 27 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + CBAM, attention pool | Vidal | 9 | 33 | 7 | 201 |
