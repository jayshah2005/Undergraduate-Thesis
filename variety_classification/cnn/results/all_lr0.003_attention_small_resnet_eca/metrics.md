# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.901 [0.891, 0.911] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.984 | 0.953 |
| small ResNet + ECA, attention pool | Cab Franc | 0.816 | 0.861 |
| small ResNet + ECA, attention pool | Chardonnay | 0.996 | 0.984 |
| small ResNet + ECA, attention pool | Vidal | 0.808 | 0.802 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 244 | 0 | 0 | 4 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 204 | 1 | 45 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + ECA, attention pool | Vidal | 12 | 33 | 3 | 202 |
