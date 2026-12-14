# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.920 [0.908, 0.932] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.960 | 0.948 |
| small ResNet, attention pool | Cab Franc | 0.880 | 0.902 |
| small ResNet, attention pool | Chardonnay | 0.996 | 0.954 |
| small ResNet, attention pool | Vidal | 0.844 | 0.872 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 238 | 0 | 8 | 2 |
| small ResNet, attention pool | Cab Franc | 0 | 220 | 2 | 28 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet, attention pool | Vidal | 13 | 24 | 2 | 211 |
