# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.912 [0.901, 0.923] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.940 | 0.955 |
| CNN + CBAM, attention pool | Cab Franc | 0.932 | 0.844 |
| CNN + CBAM, attention pool | Chardonnay | 0.992 | 0.965 |
| CNN + CBAM, attention pool | Vidal | 0.784 | 0.887 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 233 | 1 | 6 | 8 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 233 | 1 | 16 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 1 | 248 | 1 |
| CNN + CBAM, attention pool | Vidal | 11 | 41 | 2 | 196 |
