# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.894 [0.883, 0.905] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.988 | 0.854 |
| CNN + ECA, mean pool | Cab Franc | 0.800 | 0.966 |
| CNN + ECA, mean pool | Chardonnay | 0.980 | 0.996 |
| CNN + ECA, mean pool | Vidal | 0.808 | 0.783 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 245 | 0 | 0 | 3 |
| CNN + ECA, mean pool | Cab Franc | 1 | 200 | 1 | 48 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 245 | 5 |
| CNN + ECA, mean pool | Vidal | 41 | 7 | 0 | 202 |
