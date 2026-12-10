# Variety CNN: CNN, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.872 [0.857, 0.886] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.931 | 0.906 |
| CNN, attention pool | Cab Franc | 0.792 | 0.896 |
| CNN, attention pool | Chardonnay | 0.952 | 0.944 |
| CNN, attention pool | Vidal | 0.812 | 0.752 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 231 | 0 | 10 | 7 |
| CNN, attention pool | Cab Franc | 0 | 198 | 1 | 51 |
| CNN, attention pool | Chardonnay | 0 | 3 | 238 | 9 |
| CNN, attention pool | Vidal | 24 | 20 | 3 | 203 |
