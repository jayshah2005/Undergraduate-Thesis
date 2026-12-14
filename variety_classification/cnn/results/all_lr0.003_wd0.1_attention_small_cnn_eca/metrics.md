# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.893 [0.880, 0.906] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.956 | 0.975 |
| CNN + ECA, attention pool | Cab Franc | 0.852 | 0.816 |
| CNN + ECA, attention pool | Chardonnay | 0.980 | 0.976 |
| CNN + ECA, attention pool | Vidal | 0.784 | 0.807 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 237 | 0 | 3 | 8 |
| CNN + ECA, attention pool | Cab Franc | 0 | 213 | 1 | 36 |
| CNN + ECA, attention pool | Chardonnay | 0 | 2 | 245 | 3 |
| CNN + ECA, attention pool | Vidal | 6 | 46 | 2 | 196 |
