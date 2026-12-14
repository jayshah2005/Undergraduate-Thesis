# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.920 [0.911, 0.929] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.992 | 0.957 |
| small ResNet + ECA, attention pool | Cab Franc | 0.892 | 0.854 |
| small ResNet + ECA, attention pool | Chardonnay | 0.996 | 0.976 |
| small ResNet + ECA, attention pool | Vidal | 0.800 | 0.889 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 246 | 0 | 0 | 2 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 223 | 5 | 22 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + ECA, attention pool | Vidal | 11 | 38 | 1 | 200 |
