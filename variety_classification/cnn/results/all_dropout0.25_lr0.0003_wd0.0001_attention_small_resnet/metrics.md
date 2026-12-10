# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.914 [0.902, 0.926] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.968 | 0.984 |
| small ResNet, attention pool | Cab Franc | 0.852 | 0.866 |
| small ResNet, attention pool | Chardonnay | 0.984 | 0.972 |
| small ResNet, attention pool | Vidal | 0.852 | 0.835 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 240 | 0 | 6 | 2 |
| small ResNet, attention pool | Cab Franc | 0 | 213 | 1 | 36 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 246 | 4 |
| small ResNet, attention pool | Vidal | 4 | 33 | 0 | 213 |
