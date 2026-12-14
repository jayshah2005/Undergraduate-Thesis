# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.907 [0.895, 0.919] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.944 | 0.979 |
| small ResNet, attention pool | Cab Franc | 0.864 | 0.861 |
| small ResNet, attention pool | Chardonnay | 0.980 | 0.968 |
| small ResNet, attention pool | Vidal | 0.840 | 0.824 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 234 | 0 | 7 | 7 |
| small ResNet, attention pool | Cab Franc | 0 | 216 | 1 | 33 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 245 | 5 |
| small ResNet, attention pool | Vidal | 5 | 35 | 0 | 210 |
