# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.900 [0.889, 0.911] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 1.000 | 0.984 |
| CNN + ECA, mean pool | Cab Franc | 0.844 | 0.834 |
| CNN + ECA, mean pool | Chardonnay | 0.948 | 0.983 |
| CNN + ECA, mean pool | Vidal | 0.808 | 0.802 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 248 | 0 | 0 | 0 |
| CNN + ECA, mean pool | Cab Franc | 0 | 211 | 2 | 37 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 237 | 13 |
| CNN + ECA, mean pool | Vidal | 4 | 42 | 2 | 202 |
