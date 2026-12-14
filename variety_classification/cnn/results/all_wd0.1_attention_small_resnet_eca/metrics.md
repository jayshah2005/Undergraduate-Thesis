# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.900 [0.887, 0.912] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.968 | 0.988 |
| small ResNet + ECA, attention pool | Cab Franc | 0.840 | 0.840 |
| small ResNet + ECA, attention pool | Chardonnay | 0.968 | 0.980 |
| small ResNet + ECA, attention pool | Vidal | 0.824 | 0.798 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 240 | 0 | 1 | 7 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 210 | 2 | 38 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 1 | 242 | 7 |
| small ResNet + ECA, attention pool | Vidal | 3 | 39 | 2 | 206 |
