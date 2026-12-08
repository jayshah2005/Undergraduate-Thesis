# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.902 [0.891, 0.913] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.980 | 0.996 |
| small ResNet, mean pool | Cab Franc | 0.868 | 0.801 |
| small ResNet, mean pool | Chardonnay | 0.980 | 0.984 |
| small ResNet, mean pool | Vidal | 0.780 | 0.833 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 243 | 0 | 3 | 2 |
| small ResNet, mean pool | Cab Franc | 0 | 217 | 1 | 32 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 245 | 5 |
| small ResNet, mean pool | Vidal | 1 | 54 | 0 | 195 |
