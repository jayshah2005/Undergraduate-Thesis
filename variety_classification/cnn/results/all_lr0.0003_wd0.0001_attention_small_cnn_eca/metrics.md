# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.904 [0.894, 0.914] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.988 | 0.984 |
| CNN + ECA, attention pool | Cab Franc | 0.844 | 0.824 |
| CNN + ECA, attention pool | Chardonnay | 0.980 | 0.992 |
| CNN + ECA, attention pool | Vidal | 0.804 | 0.817 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 245 | 0 | 1 | 2 |
| CNN + ECA, attention pool | Cab Franc | 0 | 211 | 1 | 38 |
| CNN + ECA, attention pool | Chardonnay | 0 | 0 | 245 | 5 |
| CNN + ECA, attention pool | Vidal | 4 | 45 | 0 | 201 |
