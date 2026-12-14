# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.897 [0.886, 0.908] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.948 | 0.951 |
| CNN + ECA, attention pool | Cab Franc | 0.840 | 0.850 |
| CNN + ECA, attention pool | Chardonnay | 0.996 | 0.969 |
| CNN + ECA, attention pool | Vidal | 0.804 | 0.814 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 235 | 0 | 8 | 5 |
| CNN + ECA, attention pool | Cab Franc | 0 | 210 | 0 | 40 |
| CNN + ECA, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN + ECA, attention pool | Vidal | 12 | 37 | 0 | 201 |
