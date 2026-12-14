# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.897 [0.885, 0.909] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.968 | 0.968 |
| CNN + ECA, attention pool | Cab Franc | 0.852 | 0.845 |
| CNN + ECA, attention pool | Chardonnay | 0.968 | 0.972 |
| CNN + ECA, attention pool | Vidal | 0.800 | 0.803 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 240 | 0 | 3 | 5 |
| CNN + ECA, attention pool | Cab Franc | 0 | 213 | 0 | 37 |
| CNN + ECA, attention pool | Chardonnay | 0 | 1 | 242 | 7 |
| CNN + ECA, attention pool | Vidal | 8 | 38 | 4 | 200 |
