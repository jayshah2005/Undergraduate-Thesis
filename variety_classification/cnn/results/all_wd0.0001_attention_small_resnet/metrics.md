# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.903 [0.893, 0.913] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.992 | 0.898 |
| small ResNet, attention pool | Cab Franc | 0.828 | 0.908 |
| small ResNet, attention pool | Chardonnay | 0.996 | 0.984 |
| small ResNet, attention pool | Vidal | 0.796 | 0.819 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 246 | 0 | 0 | 2 |
| small ResNet, attention pool | Cab Franc | 0 | 207 | 2 | 41 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet, attention pool | Vidal | 28 | 21 | 2 | 199 |
