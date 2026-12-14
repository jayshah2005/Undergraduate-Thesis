# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.899 [0.888, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.984 | 0.996 |
| small ResNet, attention pool | Cab Franc | 0.844 | 0.796 |
| small ResNet, attention pool | Chardonnay | 0.984 | 0.988 |
| small ResNet, attention pool | Vidal | 0.784 | 0.820 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 244 | 0 | 1 | 3 |
| small ResNet, attention pool | Cab Franc | 0 | 211 | 2 | 37 |
| small ResNet, attention pool | Chardonnay | 0 | 1 | 246 | 3 |
| small ResNet, attention pool | Vidal | 1 | 53 | 0 | 196 |
