# Variety CNN: CNN, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.903 [0.886, 0.919] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.927 | 0.943 |
| CNN, attention pool | Cab Franc | 0.896 | 0.885 |
| CNN, attention pool | Chardonnay | 0.960 | 0.920 |
| CNN, attention pool | Vidal | 0.828 | 0.863 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 230 | 0 | 9 | 9 |
| CNN, attention pool | Cab Franc | 1 | 224 | 8 | 17 |
| CNN, attention pool | Chardonnay | 3 | 0 | 240 | 7 |
| CNN, attention pool | Vidal | 10 | 29 | 4 | 207 |
