# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.904 [0.887, 0.920] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.931 | 0.943 |
| small ResNet, attention pool | Cab Franc | 0.888 | 0.877 |
| small ResNet, attention pool | Chardonnay | 0.972 | 0.910 |
| small ResNet, attention pool | Vidal | 0.824 | 0.884 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 231 | 0 | 12 | 5 |
| small ResNet, attention pool | Cab Franc | 5 | 222 | 5 | 18 |
| small ResNet, attention pool | Chardonnay | 3 | 0 | 243 | 4 |
| small ResNet, attention pool | Vidal | 6 | 31 | 7 | 206 |
