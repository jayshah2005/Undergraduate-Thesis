# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.907 [0.897, 0.916] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.996 | 0.965 |
| CNN + ECA, mean pool | Cab Franc | 0.820 | 0.858 |
| CNN + ECA, mean pool | Chardonnay | 0.996 | 0.950 |
| CNN + ECA, mean pool | Vidal | 0.816 | 0.846 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 247 | 0 | 0 | 1 |
| CNN + ECA, mean pool | Cab Franc | 0 | 205 | 10 | 35 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + ECA, mean pool | Vidal | 9 | 34 | 3 | 204 |
