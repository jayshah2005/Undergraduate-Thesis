# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.883 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.977 ± 0.018 | 0.954 ± 0.030 |
| small ResNet, mean pool | Cab Franc | 0.846 ± 0.053 | 0.815 ± 0.020 |
| small ResNet, mean pool | Chardonnay | 0.946 ± 0.023 | 0.973 ± 0.007 |
| small ResNet, mean pool | Vidal | 0.762 ± 0.033 | 0.796 ± 0.061 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 242.4 | 0.0 | 2.6 | 3.0 |
| small ResNet, mean pool | Cab Franc | 0.4 | 211.6 | 2.0 | 36.0 |
| small ResNet, mean pool | Chardonnay | 0.2 | 2.4 | 236.6 | 10.8 |
| small ResNet, mean pool | Vidal | 11.4 | 46.0 | 2.0 | 190.6 |
