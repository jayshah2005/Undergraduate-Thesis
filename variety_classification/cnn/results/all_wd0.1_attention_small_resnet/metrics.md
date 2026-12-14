# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.885 [0.871, 0.898] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.931 | 1.000 |
| small ResNet, attention pool | Cab Franc | 0.824 | 0.824 |
| small ResNet, attention pool | Chardonnay | 0.960 | 0.964 |
| small ResNet, attention pool | Vidal | 0.824 | 0.769 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 231 | 0 | 8 | 9 |
| small ResNet, attention pool | Cab Franc | 0 | 206 | 1 | 43 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 240 | 10 |
| small ResNet, attention pool | Vidal | 0 | 44 | 0 | 206 |
