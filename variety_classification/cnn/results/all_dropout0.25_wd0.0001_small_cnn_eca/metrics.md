# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.919 [0.910, 0.929] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.996 | 0.980 |
| CNN + ECA, mean pool | Cab Franc | 0.876 | 0.839 |
| CNN + ECA, mean pool | Chardonnay | 0.996 | 0.988 |
| CNN + ECA, mean pool | Vidal | 0.808 | 0.867 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 247 | 0 | 0 | 1 |
| CNN + ECA, mean pool | Cab Franc | 0 | 219 | 2 | 29 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + ECA, mean pool | Vidal | 5 | 42 | 1 | 202 |
