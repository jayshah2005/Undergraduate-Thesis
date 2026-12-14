# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.930 [0.921, 0.938] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.980 | 1.000 |
| CNN + ECA, attention pool | Cab Franc | 0.968 | 0.812 |
| CNN + ECA, attention pool | Chardonnay | 0.988 | 0.988 |
| CNN + ECA, attention pool | Vidal | 0.784 | 0.947 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 243 | 0 | 2 | 3 |
| CNN + ECA, attention pool | Cab Franc | 0 | 242 | 1 | 7 |
| CNN + ECA, attention pool | Chardonnay | 0 | 2 | 247 | 1 |
| CNN + ECA, attention pool | Vidal | 0 | 54 | 0 | 196 |
