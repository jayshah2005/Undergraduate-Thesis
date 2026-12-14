# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.920 [0.908, 0.931] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.976 | 0.976 |
| CNN + CBAM, attention pool | Cab Franc | 0.880 | 0.863 |
| CNN + CBAM, attention pool | Chardonnay | 0.988 | 0.992 |
| CNN + CBAM, attention pool | Vidal | 0.836 | 0.850 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 242 | 0 | 1 | 5 |
| CNN + CBAM, attention pool | Cab Franc | 0 | 220 | 1 | 29 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 247 | 3 |
| CNN + CBAM, attention pool | Vidal | 6 | 35 | 0 | 209 |
