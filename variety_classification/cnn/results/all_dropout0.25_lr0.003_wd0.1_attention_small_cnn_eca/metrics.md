# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.892 [0.878, 0.904] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.956 | 0.992 |
| CNN + ECA, attention pool | Cab Franc | 0.840 | 0.811 |
| CNN + ECA, attention pool | Chardonnay | 0.972 | 0.988 |
| CNN + ECA, attention pool | Vidal | 0.800 | 0.787 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 237 | 0 | 3 | 8 |
| CNN + ECA, attention pool | Cab Franc | 0 | 210 | 0 | 40 |
| CNN + ECA, attention pool | Chardonnay | 0 | 1 | 243 | 6 |
| CNN + ECA, attention pool | Vidal | 2 | 48 | 0 | 200 |
