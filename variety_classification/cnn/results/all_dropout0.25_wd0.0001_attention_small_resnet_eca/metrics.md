# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.915 [0.905, 0.925] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.992 | 0.980 |
| small ResNet + ECA, attention pool | Cab Franc | 0.868 | 0.831 |
| small ResNet + ECA, attention pool | Chardonnay | 0.992 | 0.996 |
| small ResNet + ECA, attention pool | Vidal | 0.808 | 0.852 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 246 | 0 | 0 | 2 |
| small ResNet + ECA, attention pool | Cab Franc | 1 | 217 | 1 | 31 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet + ECA, attention pool | Vidal | 4 | 44 | 0 | 202 |
