# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.895 [0.884, 0.906] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.907 | 0.949 |
| CNN + ECA, attention pool | Cab Franc | 0.872 | 0.855 |
| CNN + ECA, attention pool | Chardonnay | 1.000 | 0.919 |
| CNN + ECA, attention pool | Vidal | 0.800 | 0.855 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 225 | 0 | 13 | 10 |
| CNN + ECA, attention pool | Cab Franc | 0 | 218 | 8 | 24 |
| CNN + ECA, attention pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN + ECA, attention pool | Vidal | 12 | 37 | 1 | 200 |
