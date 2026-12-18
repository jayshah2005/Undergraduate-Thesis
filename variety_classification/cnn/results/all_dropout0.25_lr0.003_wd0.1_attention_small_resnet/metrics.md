# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.863 ± 0.026 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.893 ± 0.039 | 0.903 ± 0.069 |
| small ResNet, attention pool | Cab Franc | 0.818 ± 0.078 | 0.867 ± 0.070 |
| small ResNet, attention pool | Chardonnay | 0.969 ± 0.019 | 0.933 ± 0.033 |
| small ResNet, attention pool | Vidal | 0.774 ± 0.011 | 0.765 ± 0.083 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 221.4 | 1.4 | 9.4 | 15.8 |
| small ResNet, attention pool | Cab Franc | 0.6 | 204.6 | 4.0 | 40.8 |
| small ResNet, attention pool | Chardonnay | 1.4 | 1.6 | 242.2 | 4.8 |
| small ResNet, attention pool | Vidal | 22.6 | 29.6 | 4.4 | 193.4 |
