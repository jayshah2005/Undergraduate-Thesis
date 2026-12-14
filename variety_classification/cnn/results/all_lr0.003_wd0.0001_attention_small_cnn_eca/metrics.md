# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.899 [0.888, 0.909] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.976 | 0.883 |
| CNN + ECA, attention pool | Cab Franc | 0.844 | 0.898 |
| CNN + ECA, attention pool | Chardonnay | 0.976 | 0.988 |
| CNN + ECA, attention pool | Vidal | 0.800 | 0.826 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 242 | 0 | 2 | 4 |
| CNN + ECA, attention pool | Cab Franc | 5 | 211 | 1 | 33 |
| CNN + ECA, attention pool | Chardonnay | 0 | 1 | 244 | 5 |
| CNN + ECA, attention pool | Vidal | 27 | 23 | 0 | 200 |
