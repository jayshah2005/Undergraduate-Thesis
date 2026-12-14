# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.895 [0.883, 0.906] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.956 | 0.988 |
| CNN + ECA, attention pool | Cab Franc | 0.852 | 0.807 |
| CNN + ECA, attention pool | Chardonnay | 0.996 | 0.969 |
| CNN + ECA, attention pool | Vidal | 0.776 | 0.819 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 237 | 0 | 4 | 7 |
| CNN + ECA, attention pool | Cab Franc | 0 | 213 | 2 | 35 |
| CNN + ECA, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + ECA, attention pool | Vidal | 3 | 51 | 2 | 194 |
