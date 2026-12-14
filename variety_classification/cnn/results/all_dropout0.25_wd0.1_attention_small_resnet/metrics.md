# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.902 [0.888, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.952 | 0.929 |
| small ResNet, attention pool | Cab Franc | 0.848 | 0.926 |
| small ResNet, attention pool | Chardonnay | 0.952 | 0.983 |
| small ResNet, attention pool | Vidal | 0.856 | 0.784 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 236 | 0 | 1 | 11 |
| small ResNet, attention pool | Cab Franc | 0 | 212 | 2 | 36 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 238 | 12 |
| small ResNet, attention pool | Vidal | 18 | 17 | 1 | 214 |
