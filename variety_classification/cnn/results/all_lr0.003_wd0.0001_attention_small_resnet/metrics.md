# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.902 [0.891, 0.913] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.931 | 0.971 |
| small ResNet, attention pool | Cab Franc | 0.884 | 0.850 |
| small ResNet, attention pool | Chardonnay | 0.988 | 0.950 |
| small ResNet, attention pool | Vidal | 0.804 | 0.838 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 231 | 0 | 8 | 9 |
| small ResNet, attention pool | Cab Franc | 0 | 221 | 2 | 27 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 247 | 3 |
| small ResNet, attention pool | Vidal | 7 | 39 | 3 | 201 |
