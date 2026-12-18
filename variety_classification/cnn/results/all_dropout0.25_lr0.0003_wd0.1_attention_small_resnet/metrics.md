# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.888 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.909 ± 0.068 | 0.967 ± 0.031 |
| small ResNet, attention pool | Cab Franc | 0.837 ± 0.050 | 0.871 ± 0.045 |
| small ResNet, attention pool | Chardonnay | 0.963 ± 0.020 | 0.929 ± 0.020 |
| small ResNet, attention pool | Vidal | 0.843 ± 0.038 | 0.801 ± 0.044 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 225.4 | 0.0 | 10.6 | 12.0 |
| small ResNet, attention pool | Cab Franc | 0.4 | 209.2 | 6.0 | 34.4 |
| small ResNet, attention pool | Chardonnay | 0.4 | 1.8 | 240.8 | 7.0 |
| small ResNet, attention pool | Vidal | 7.4 | 29.8 | 2.0 | 210.8 |
