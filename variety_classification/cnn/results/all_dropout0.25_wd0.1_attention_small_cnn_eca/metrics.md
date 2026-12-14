# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.908 [0.897, 0.918] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.980 | 0.957 |
| CNN + ECA, attention pool | Cab Franc | 0.852 | 0.855 |
| CNN + ECA, attention pool | Chardonnay | 0.992 | 0.984 |
| CNN + ECA, attention pool | Vidal | 0.808 | 0.831 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 243 | 0 | 2 | 3 |
| CNN + ECA, attention pool | Cab Franc | 0 | 213 | 1 | 36 |
| CNN + ECA, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN + ECA, attention pool | Vidal | 11 | 36 | 1 | 202 |
