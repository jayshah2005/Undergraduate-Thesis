# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.901 [0.889, 0.913] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.976 | 0.980 |
| small ResNet, attention pool | Cab Franc | 0.848 | 0.825 |
| small ResNet, attention pool | Chardonnay | 0.976 | 0.996 |
| small ResNet, attention pool | Vidal | 0.804 | 0.807 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 242 | 0 | 1 | 5 |
| small ResNet, attention pool | Cab Franc | 0 | 212 | 0 | 38 |
| small ResNet, attention pool | Chardonnay | 0 | 1 | 244 | 5 |
| small ResNet, attention pool | Vidal | 5 | 44 | 0 | 201 |
