# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.878 ± 0.026 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.951 ± 0.027 | 0.976 ± 0.039 |
| small ResNet, mean pool | Cab Franc | 0.829 ± 0.046 | 0.812 ± 0.032 |
| small ResNet, mean pool | Chardonnay | 0.944 ± 0.041 | 0.970 ± 0.024 |
| small ResNet, mean pool | Vidal | 0.787 ± 0.038 | 0.766 ± 0.057 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 235.8 | 0.0 | 5.6 | 6.6 |
| small ResNet, mean pool | Cab Franc | 0.0 | 207.2 | 1.0 | 41.8 |
| small ResNet, mean pool | Chardonnay | 0.0 | 1.8 | 236.0 | 12.2 |
| small ResNet, mean pool | Vidal | 6.0 | 46.4 | 0.8 | 196.8 |
