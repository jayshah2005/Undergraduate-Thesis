# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.915 [0.904, 0.924] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.992 | 1.000 |
| CNN + ECA, mean pool | Cab Franc | 0.872 | 0.816 |
| CNN + ECA, mean pool | Chardonnay | 0.992 | 0.996 |
| CNN + ECA, mean pool | Vidal | 0.804 | 0.852 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 246 | 0 | 1 | 1 |
| CNN + ECA, mean pool | Cab Franc | 0 | 218 | 0 | 32 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN + ECA, mean pool | Vidal | 0 | 49 | 0 | 201 |
