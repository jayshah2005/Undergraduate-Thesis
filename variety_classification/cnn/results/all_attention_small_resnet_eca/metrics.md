# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.909 [0.899, 0.918] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.992 | 0.872 |
| small ResNet + ECA, attention pool | Cab Franc | 0.836 | 0.954 |
| small ResNet + ECA, attention pool | Chardonnay | 0.992 | 0.996 |
| small ResNet + ECA, attention pool | Vidal | 0.816 | 0.823 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 246 | 0 | 0 | 2 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 209 | 1 | 40 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet + ECA, attention pool | Vidal | 36 | 10 | 0 | 204 |
