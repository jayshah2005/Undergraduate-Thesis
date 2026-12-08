# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.895 [0.885, 0.905] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.980 | 0.871 |
| small ResNet, attention pool | Cab Franc | 0.808 | 0.948 |
| small ResNet, attention pool | Chardonnay | 0.992 | 0.969 |
| small ResNet, attention pool | Vidal | 0.800 | 0.800 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 243 | 0 | 2 | 3 |
| small ResNet, attention pool | Cab Franc | 0 | 202 | 3 | 45 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet, attention pool | Vidal | 36 | 11 | 3 | 200 |
