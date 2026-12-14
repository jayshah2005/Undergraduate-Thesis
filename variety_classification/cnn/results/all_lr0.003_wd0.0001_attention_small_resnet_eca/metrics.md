# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.908 [0.896, 0.919] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.976 | 1.000 |
| small ResNet + ECA, attention pool | Cab Franc | 0.836 | 0.839 |
| small ResNet + ECA, attention pool | Chardonnay | 0.984 | 0.984 |
| small ResNet + ECA, attention pool | Vidal | 0.836 | 0.813 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 242 | 0 | 2 | 4 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 209 | 1 | 40 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 246 | 4 |
| small ResNet + ECA, attention pool | Vidal | 0 | 40 | 1 | 209 |
