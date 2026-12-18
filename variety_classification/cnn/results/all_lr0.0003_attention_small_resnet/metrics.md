# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.895 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.964 ± 0.019 | 0.926 ± 0.055 |
| small ResNet, attention pool | Cab Franc | 0.854 ± 0.029 | 0.866 ± 0.026 |
| small ResNet, attention pool | Chardonnay | 0.954 ± 0.069 | 0.950 ± 0.034 |
| small ResNet, attention pool | Vidal | 0.810 ± 0.051 | 0.842 ± 0.044 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 239.0 | 0.0 | 2.8 | 6.2 |
| small ResNet, attention pool | Cab Franc | 0.4 | 213.4 | 7.6 | 28.6 |
| small ResNet, attention pool | Chardonnay | 0.2 | 7.2 | 238.4 | 4.2 |
| small ResNet, attention pool | Vidal | 19.2 | 25.8 | 2.6 | 202.4 |
