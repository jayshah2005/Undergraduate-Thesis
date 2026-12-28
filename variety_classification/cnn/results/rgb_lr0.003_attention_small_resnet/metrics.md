# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.859 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.815 ± 0.061 | 0.912 ± 0.021 |
| small ResNet, attention pool | Cab Franc | 0.877 ± 0.017 | 0.847 ± 0.026 |
| small ResNet, attention pool | Chardonnay | 0.935 ± 0.029 | 0.843 ± 0.038 |
| small ResNet, attention pool | Vidal | 0.809 ± 0.030 | 0.844 ± 0.029 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 202.0 | 6.8 | 24.2 | 15.0 |
| small ResNet, attention pool | Cab Franc | 4.6 | 219.2 | 10.8 | 15.4 |
| small ResNet, attention pool | Chardonnay | 7.6 | 1.2 | 233.8 | 7.4 |
| small ResNet, attention pool | Vidal | 7.4 | 31.6 | 8.8 | 202.2 |
