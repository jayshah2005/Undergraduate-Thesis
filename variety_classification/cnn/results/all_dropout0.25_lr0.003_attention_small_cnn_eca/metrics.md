# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.903 [0.892, 0.914] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.964 | 0.945 |
| CNN + ECA, attention pool | Cab Franc | 0.844 | 0.844 |
| CNN + ECA, attention pool | Chardonnay | 1.000 | 0.977 |
| CNN + ECA, attention pool | Vidal | 0.804 | 0.841 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 239 | 0 | 0 | 9 |
| CNN + ECA, attention pool | Cab Franc | 7 | 211 | 3 | 29 |
| CNN + ECA, attention pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN + ECA, attention pool | Vidal | 7 | 39 | 3 | 201 |
