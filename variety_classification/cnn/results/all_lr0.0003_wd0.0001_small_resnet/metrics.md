# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.881 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.955 ± 0.033 | 0.923 ± 0.077 |
| small ResNet, mean pool | Cab Franc | 0.831 ± 0.034 | 0.854 ± 0.060 |
| small ResNet, mean pool | Chardonnay | 0.961 ± 0.030 | 0.978 ± 0.022 |
| small ResNet, mean pool | Vidal | 0.778 ± 0.020 | 0.780 ± 0.047 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 236.8 | 0.4 | 2.8 | 8.0 |
| small ResNet, mean pool | Cab Franc | 2.4 | 207.8 | 2.0 | 37.8 |
| small ResNet, mean pool | Chardonnay | 0.2 | 0.0 | 240.2 | 9.6 |
| small ResNet, mean pool | Vidal | 18.6 | 36.4 | 0.6 | 194.4 |
