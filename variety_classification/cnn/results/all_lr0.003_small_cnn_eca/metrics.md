# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.885 [0.874, 0.896] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.960 | 0.944 |
| CNN + ECA, mean pool | Cab Franc | 0.840 | 0.824 |
| CNN + ECA, mean pool | Chardonnay | 1.000 | 0.965 |
| CNN + ECA, mean pool | Vidal | 0.740 | 0.797 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 238 | 0 | 0 | 10 |
| CNN + ECA, mean pool | Cab Franc | 0 | 210 | 3 | 37 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN + ECA, mean pool | Vidal | 14 | 45 | 6 | 185 |
