# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.910 [0.899, 0.921] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.980 | 0.946 |
| CNN + ECA, attention pool | Cab Franc | 0.868 | 0.851 |
| CNN + ECA, attention pool | Chardonnay | 1.000 | 0.996 |
| CNN + ECA, attention pool | Vidal | 0.792 | 0.843 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 243 | 0 | 0 | 5 |
| CNN + ECA, attention pool | Cab Franc | 0 | 217 | 1 | 32 |
| CNN + ECA, attention pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN + ECA, attention pool | Vidal | 14 | 38 | 0 | 198 |
