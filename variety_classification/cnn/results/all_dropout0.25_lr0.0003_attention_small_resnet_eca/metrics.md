# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.915 [0.906, 0.924] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 1.000 | 0.996 |
| small ResNet + ECA, attention pool | Cab Franc | 0.856 | 0.820 |
| small ResNet + ECA, attention pool | Chardonnay | 0.996 | 0.996 |
| small ResNet + ECA, attention pool | Vidal | 0.808 | 0.849 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 248 | 0 | 0 | 0 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 214 | 1 | 35 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + ECA, attention pool | Vidal | 1 | 47 | 0 | 202 |
