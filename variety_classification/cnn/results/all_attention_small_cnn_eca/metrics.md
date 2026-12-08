# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.905 [0.893, 0.917] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.948 | 0.936 |
| CNN + ECA, attention pool | Cab Franc | 0.900 | 0.852 |
| CNN + ECA, attention pool | Chardonnay | 0.988 | 0.984 |
| CNN + ECA, attention pool | Vidal | 0.784 | 0.845 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 235 | 0 | 3 | 10 |
| CNN + ECA, attention pool | Cab Franc | 0 | 225 | 1 | 24 |
| CNN + ECA, attention pool | Chardonnay | 0 | 1 | 247 | 2 |
| CNN + ECA, attention pool | Vidal | 16 | 38 | 0 | 196 |
