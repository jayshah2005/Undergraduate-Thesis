# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.911 [0.901, 0.921] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.984 | 0.914 |
| small ResNet, attention pool | Cab Franc | 0.868 | 0.893 |
| small ResNet, attention pool | Chardonnay | 0.992 | 0.980 |
| small ResNet, attention pool | Vidal | 0.800 | 0.851 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 244 | 0 | 0 | 4 |
| small ResNet, attention pool | Cab Franc | 0 | 217 | 4 | 29 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet, attention pool | Vidal | 23 | 26 | 1 | 200 |
