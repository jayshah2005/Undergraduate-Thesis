# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.892 [0.880, 0.904] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.944 | 0.975 |
| small ResNet, attention pool | Cab Franc | 0.840 | 0.833 |
| small ResNet, attention pool | Chardonnay | 0.980 | 0.965 |
| small ResNet, attention pool | Vidal | 0.804 | 0.798 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 234 | 0 | 6 | 8 |
| small ResNet, attention pool | Cab Franc | 0 | 210 | 2 | 38 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 245 | 5 |
| small ResNet, attention pool | Vidal | 6 | 42 | 1 | 201 |
