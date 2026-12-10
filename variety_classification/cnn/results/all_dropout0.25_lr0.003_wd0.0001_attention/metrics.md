# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.891 [0.878, 0.903] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.964 | 1.000 |
| CNN, attention pool | Cab Franc | 0.820 | 0.817 |
| CNN, attention pool | Chardonnay | 0.972 | 0.984 |
| CNN, attention pool | Vidal | 0.808 | 0.774 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 239 | 0 | 1 | 8 |
| CNN, attention pool | Cab Franc | 0 | 205 | 1 | 44 |
| CNN, attention pool | Chardonnay | 0 | 0 | 243 | 7 |
| CNN, attention pool | Vidal | 0 | 46 | 2 | 202 |
