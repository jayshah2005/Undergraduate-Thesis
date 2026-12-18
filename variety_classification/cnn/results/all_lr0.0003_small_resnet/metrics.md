# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.883 ± 0.007 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.955 ± 0.034 | 0.961 ± 0.065 |
| small ResNet, mean pool | Cab Franc | 0.860 ± 0.049 | 0.815 ± 0.044 |
| small ResNet, mean pool | Chardonnay | 0.959 ± 0.044 | 0.948 ± 0.029 |
| small ResNet, mean pool | Vidal | 0.757 ± 0.049 | 0.815 ± 0.038 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 236.8 | 0.2 | 4.6 | 6.4 |
| small ResNet, mean pool | Cab Franc | 2.4 | 215.0 | 4.2 | 28.4 |
| small ResNet, mean pool | Chardonnay | 0.0 | 1.4 | 239.8 | 8.8 |
| small ResNet, mean pool | Vidal | 8.0 | 48.0 | 4.8 | 189.2 |
