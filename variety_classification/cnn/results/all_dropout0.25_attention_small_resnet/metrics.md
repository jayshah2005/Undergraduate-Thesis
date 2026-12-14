# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.908 [0.897, 0.919] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.980 | 0.935 |
| small ResNet, attention pool | Cab Franc | 0.848 | 0.883 |
| small ResNet, attention pool | Chardonnay | 0.988 | 0.976 |
| small ResNet, attention pool | Vidal | 0.816 | 0.833 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 243 | 0 | 3 | 2 |
| small ResNet, attention pool | Cab Franc | 0 | 212 | 2 | 36 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 247 | 3 |
| small ResNet, attention pool | Vidal | 17 | 28 | 1 | 204 |
