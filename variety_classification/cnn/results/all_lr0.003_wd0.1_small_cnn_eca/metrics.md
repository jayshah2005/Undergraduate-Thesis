# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.916 [0.905, 0.926] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.984 | 0.984 |
| CNN + ECA, mean pool | Cab Franc | 0.884 | 0.828 |
| CNN + ECA, mean pool | Chardonnay | 0.996 | 0.984 |
| CNN + ECA, mean pool | Vidal | 0.800 | 0.870 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 244 | 0 | 1 | 3 |
| CNN + ECA, mean pool | Cab Franc | 2 | 221 | 1 | 26 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + ECA, mean pool | Vidal | 2 | 46 | 2 | 200 |
