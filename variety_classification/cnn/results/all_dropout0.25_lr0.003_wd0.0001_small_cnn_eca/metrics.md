# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.914 [0.904, 0.923] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.988 | 0.980 |
| CNN + ECA, mean pool | Cab Franc | 0.864 | 0.834 |
| CNN + ECA, mean pool | Chardonnay | 1.000 | 0.977 |
| CNN + ECA, mean pool | Vidal | 0.804 | 0.863 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 245 | 0 | 0 | 3 |
| CNN + ECA, mean pool | Cab Franc | 0 | 216 | 5 | 29 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN + ECA, mean pool | Vidal | 5 | 43 | 1 | 201 |
