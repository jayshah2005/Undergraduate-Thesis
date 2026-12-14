# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.897 [0.885, 0.908] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.980 | 0.938 |
| CNN + ECA, attention pool | Cab Franc | 0.928 | 0.808 |
| CNN + ECA, attention pool | Chardonnay | 0.992 | 0.961 |
| CNN + ECA, attention pool | Vidal | 0.688 | 0.887 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 243 | 0 | 1 | 4 |
| CNN + ECA, attention pool | Cab Franc | 0 | 232 | 1 | 17 |
| CNN + ECA, attention pool | Chardonnay | 0 | 1 | 248 | 1 |
| CNN + ECA, attention pool | Vidal | 16 | 54 | 8 | 172 |
