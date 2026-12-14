# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.910 [0.898, 0.922] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.964 | 0.976 |
| small ResNet, attention pool | Cab Franc | 0.900 | 0.840 |
| small ResNet, attention pool | Chardonnay | 0.976 | 0.968 |
| small ResNet, attention pool | Vidal | 0.800 | 0.858 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 239 | 0 | 6 | 3 |
| small ResNet, attention pool | Cab Franc | 0 | 225 | 1 | 24 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 244 | 6 |
| small ResNet, attention pool | Vidal | 6 | 43 | 1 | 200 |
