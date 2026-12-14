# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.912 [0.901, 0.923] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.984 | 0.996 |
| CNN + ECA, mean pool | Cab Franc | 0.884 | 0.810 |
| CNN + ECA, mean pool | Chardonnay | 0.996 | 0.969 |
| CNN + ECA, mean pool | Vidal | 0.784 | 0.879 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 244 | 0 | 0 | 4 |
| CNN + ECA, mean pool | Cab Franc | 0 | 221 | 7 | 22 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + ECA, mean pool | Vidal | 1 | 52 | 1 | 196 |
