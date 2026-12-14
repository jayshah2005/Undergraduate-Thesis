# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.922 [0.912, 0.932] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.980 | 0.996 |
| CNN + ECA, mean pool | Cab Franc | 0.908 | 0.822 |
| CNN + ECA, mean pool | Chardonnay | 1.000 | 0.977 |
| CNN + ECA, mean pool | Vidal | 0.800 | 0.901 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 243 | 0 | 4 | 1 |
| CNN + ECA, mean pool | Cab Franc | 0 | 227 | 2 | 21 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN + ECA, mean pool | Vidal | 1 | 49 | 0 | 200 |
