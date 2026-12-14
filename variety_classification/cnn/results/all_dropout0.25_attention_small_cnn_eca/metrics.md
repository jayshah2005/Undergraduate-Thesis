# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.918 [0.908, 0.927] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.980 | 0.938 |
| CNN + ECA, attention pool | Cab Franc | 0.892 | 0.868 |
| CNN + ECA, attention pool | Chardonnay | 1.000 | 0.962 |
| CNN + ECA, attention pool | Vidal | 0.800 | 0.901 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 243 | 0 | 2 | 3 |
| CNN + ECA, attention pool | Cab Franc | 1 | 223 | 7 | 19 |
| CNN + ECA, attention pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN + ECA, attention pool | Vidal | 15 | 34 | 1 | 200 |
