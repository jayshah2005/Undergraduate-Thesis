# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.887 [0.873, 0.899] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.935 | 0.971 |
| CNN + ECA, attention pool | Cab Franc | 0.836 | 0.839 |
| CNN + ECA, attention pool | Chardonnay | 0.964 | 0.960 |
| CNN + ECA, attention pool | Vidal | 0.812 | 0.784 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 232 | 0 | 9 | 7 |
| CNN + ECA, attention pool | Cab Franc | 0 | 209 | 1 | 40 |
| CNN + ECA, attention pool | Chardonnay | 0 | 0 | 241 | 9 |
| CNN + ECA, attention pool | Vidal | 7 | 40 | 0 | 203 |
