# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.902 [0.892, 0.913] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.935 | 0.939 |
| CNN + ECA, attention pool | Cab Franc | 0.872 | 0.862 |
| CNN + ECA, attention pool | Chardonnay | 1.000 | 0.947 |
| CNN + ECA, attention pool | Vidal | 0.800 | 0.855 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 232 | 0 | 12 | 4 |
| CNN + ECA, attention pool | Cab Franc | 0 | 218 | 2 | 30 |
| CNN + ECA, attention pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN + ECA, attention pool | Vidal | 15 | 35 | 0 | 200 |
