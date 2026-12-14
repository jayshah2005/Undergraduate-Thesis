# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.900 [0.889, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.992 | 0.935 |
| CNN + ECA, mean pool | Cab Franc | 0.828 | 0.855 |
| CNN + ECA, mean pool | Chardonnay | 0.996 | 0.976 |
| CNN + ECA, mean pool | Vidal | 0.784 | 0.824 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 246 | 0 | 0 | 2 |
| CNN + ECA, mean pool | Cab Franc | 0 | 207 | 4 | 39 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + ECA, mean pool | Vidal | 17 | 35 | 2 | 196 |
