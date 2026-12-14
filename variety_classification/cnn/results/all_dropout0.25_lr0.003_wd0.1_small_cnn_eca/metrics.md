# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.913 [0.903, 0.923] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.996 | 0.992 |
| CNN + ECA, mean pool | Cab Franc | 0.856 | 0.820 |
| CNN + ECA, mean pool | Chardonnay | 0.996 | 0.980 |
| CNN + ECA, mean pool | Vidal | 0.804 | 0.859 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 247 | 0 | 0 | 1 |
| CNN + ECA, mean pool | Cab Franc | 0 | 214 | 5 | 31 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + ECA, mean pool | Vidal | 2 | 47 | 0 | 201 |
