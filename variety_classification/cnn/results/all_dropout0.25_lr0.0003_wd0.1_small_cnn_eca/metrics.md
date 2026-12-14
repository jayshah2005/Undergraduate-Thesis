# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.904 [0.894, 0.914] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.980 | 0.953 |
| CNN + ECA, mean pool | Cab Franc | 0.852 | 0.835 |
| CNN + ECA, mean pool | Chardonnay | 1.000 | 0.969 |
| CNN + ECA, mean pool | Vidal | 0.784 | 0.852 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 243 | 0 | 1 | 4 |
| CNN + ECA, mean pool | Cab Franc | 0 | 213 | 7 | 30 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN + ECA, mean pool | Vidal | 12 | 42 | 0 | 196 |
