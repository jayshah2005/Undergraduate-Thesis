# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.932 [0.924, 0.940] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.980 | 0.992 |
| small ResNet + ECA, attention pool | Cab Franc | 0.952 | 0.832 |
| small ResNet + ECA, attention pool | Chardonnay | 0.996 | 0.992 |
| small ResNet + ECA, attention pool | Vidal | 0.800 | 0.926 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 243 | 0 | 0 | 5 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 238 | 2 | 10 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + ECA, attention pool | Vidal | 2 | 48 | 0 | 200 |
