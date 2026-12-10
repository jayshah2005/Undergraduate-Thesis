# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.913 [0.902, 0.924] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.984 | 0.957 |
| small ResNet, attention pool | Cab Franc | 0.864 | 0.857 |
| small ResNet, attention pool | Chardonnay | 0.992 | 0.965 |
| small ResNet, attention pool | Vidal | 0.812 | 0.868 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 244 | 0 | 4 | 0 |
| small ResNet, attention pool | Cab Franc | 0 | 216 | 5 | 29 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet, attention pool | Vidal | 11 | 36 | 0 | 203 |
