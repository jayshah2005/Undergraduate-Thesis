# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.915 [0.904, 0.925] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.968 | 0.902 |
| CNN + ECA, attention pool | Cab Franc | 0.908 | 0.890 |
| CNN + ECA, attention pool | Chardonnay | 1.000 | 0.940 |
| CNN + ECA, attention pool | Vidal | 0.784 | 0.929 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 240 | 0 | 6 | 2 |
| CNN + ECA, attention pool | Cab Franc | 2 | 227 | 8 | 13 |
| CNN + ECA, attention pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN + ECA, attention pool | Vidal | 24 | 28 | 2 | 196 |
