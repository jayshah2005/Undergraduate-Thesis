# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.915 [0.905, 0.924] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.996 | 0.950 |
| CNN + ECA, mean pool | Cab Franc | 0.892 | 0.858 |
| CNN + ECA, mean pool | Chardonnay | 0.980 | 0.984 |
| CNN + ECA, mean pool | Vidal | 0.792 | 0.865 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 247 | 0 | 1 | 0 |
| CNN + ECA, mean pool | Cab Franc | 0 | 223 | 1 | 26 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 245 | 5 |
| CNN + ECA, mean pool | Vidal | 13 | 37 | 2 | 198 |
