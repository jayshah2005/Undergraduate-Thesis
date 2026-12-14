# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.878 [0.865, 0.890] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.911 | 0.908 |
| small ResNet, attention pool | Cab Franc | 0.816 | 0.879 |
| small ResNet, attention pool | Chardonnay | 0.984 | 0.961 |
| small ResNet, attention pool | Vidal | 0.800 | 0.766 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 226 | 0 | 8 | 14 |
| small ResNet, attention pool | Cab Franc | 0 | 204 | 2 | 44 |
| small ResNet, attention pool | Chardonnay | 1 | 0 | 246 | 3 |
| small ResNet, attention pool | Vidal | 22 | 28 | 0 | 200 |
