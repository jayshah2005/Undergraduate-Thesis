# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.920 [0.910, 0.930] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.996 | 1.000 |
| CNN + CBAM, attention pool | Cab Franc | 0.840 | 0.861 |
| CNN + CBAM, attention pool | Chardonnay | 0.996 | 0.969 |
| CNN + CBAM, attention pool | Vidal | 0.848 | 0.848 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 247 | 0 | 1 | 0 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 210 | 3 | 37 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + CBAM, attention pool | Vidal | 0 | 34 | 4 | 212 |
