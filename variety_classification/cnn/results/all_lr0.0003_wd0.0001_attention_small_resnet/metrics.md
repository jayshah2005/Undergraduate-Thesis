# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.895 [0.882, 0.907] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.915 | 0.927 |
| small ResNet, attention pool | Cab Franc | 0.864 | 0.889 |
| small ResNet, attention pool | Chardonnay | 0.980 | 0.957 |
| small ResNet, attention pool | Vidal | 0.820 | 0.807 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 227 | 0 | 10 | 11 |
| small ResNet, attention pool | Cab Franc | 0 | 216 | 1 | 33 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 245 | 5 |
| small ResNet, attention pool | Vidal | 18 | 27 | 0 | 205 |
