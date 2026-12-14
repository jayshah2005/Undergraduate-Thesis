# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.892 [0.880, 0.903] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.980 | 0.964 |
| CNN + ECA, mean pool | Cab Franc | 0.816 | 0.813 |
| CNN + ECA, mean pool | Chardonnay | 0.996 | 0.984 |
| CNN + ECA, mean pool | Vidal | 0.776 | 0.802 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 243 | 0 | 1 | 4 |
| CNN + ECA, mean pool | Cab Franc | 0 | 204 | 3 | 43 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + ECA, mean pool | Vidal | 9 | 47 | 0 | 194 |
