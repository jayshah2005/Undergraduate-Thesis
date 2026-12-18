# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.874 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.931 ± 0.050 | 0.934 ± 0.085 |
| small ResNet, attention pool | Cab Franc | 0.832 ± 0.027 | 0.809 ± 0.043 |
| small ResNet, attention pool | Chardonnay | 0.947 ± 0.036 | 0.961 ± 0.030 |
| small ResNet, attention pool | Vidal | 0.786 ± 0.027 | 0.807 ± 0.044 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 230.8 | 4.4 | 5.2 | 7.6 |
| small ResNet, attention pool | Cab Franc | 5.2 | 208.0 | 3.2 | 33.6 |
| small ResNet, attention pool | Chardonnay | 2.8 | 3.6 | 236.8 | 6.8 |
| small ResNet, attention pool | Vidal | 10.0 | 41.8 | 1.6 | 196.6 |
