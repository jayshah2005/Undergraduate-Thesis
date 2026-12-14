# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.893 [0.881, 0.905] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.948 | 0.951 |
| small ResNet, attention pool | Cab Franc | 0.828 | 0.855 |
| small ResNet, attention pool | Chardonnay | 0.992 | 0.969 |
| small ResNet, attention pool | Vidal | 0.804 | 0.794 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 235 | 0 | 2 | 11 |
| small ResNet, attention pool | Cab Franc | 1 | 207 | 3 | 39 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet, attention pool | Vidal | 11 | 35 | 3 | 201 |
