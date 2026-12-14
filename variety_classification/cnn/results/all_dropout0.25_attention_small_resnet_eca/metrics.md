# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.918 [0.907, 0.929] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.972 | 0.964 |
| small ResNet + ECA, attention pool | Cab Franc | 0.872 | 0.869 |
| small ResNet + ECA, attention pool | Chardonnay | 0.996 | 0.992 |
| small ResNet + ECA, attention pool | Vidal | 0.832 | 0.846 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 241 | 0 | 1 | 6 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 218 | 1 | 31 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + ECA, attention pool | Vidal | 9 | 33 | 0 | 208 |
