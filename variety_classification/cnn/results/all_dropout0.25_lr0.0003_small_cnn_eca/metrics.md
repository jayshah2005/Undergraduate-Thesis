# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.904 [0.894, 0.913] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.996 | 0.969 |
| CNN + ECA, mean pool | Cab Franc | 0.836 | 0.823 |
| CNN + ECA, mean pool | Chardonnay | 0.996 | 0.992 |
| CNN + ECA, mean pool | Vidal | 0.788 | 0.828 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 247 | 0 | 0 | 1 |
| CNN + ECA, mean pool | Cab Franc | 0 | 209 | 2 | 39 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + ECA, mean pool | Vidal | 8 | 45 | 0 | 197 |
