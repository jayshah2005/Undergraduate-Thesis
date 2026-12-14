# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.894 [0.882, 0.906] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.960 | 0.992 |
| CNN + ECA, mean pool | Cab Franc | 0.836 | 0.807 |
| CNN + ECA, mean pool | Chardonnay | 0.988 | 0.992 |
| CNN + ECA, mean pool | Vidal | 0.792 | 0.792 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 238 | 0 | 0 | 10 |
| CNN + ECA, mean pool | Cab Franc | 1 | 209 | 1 | 39 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 247 | 3 |
| CNN + ECA, mean pool | Vidal | 1 | 50 | 1 | 198 |
