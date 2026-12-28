# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.879 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.856 ± 0.049 | 0.906 ± 0.030 |
| small ResNet, attention pool | Cab Franc | 0.882 ± 0.049 | 0.897 ± 0.026 |
| small ResNet, attention pool | Chardonnay | 0.943 ± 0.023 | 0.869 ± 0.027 |
| small ResNet, attention pool | Vidal | 0.834 ± 0.029 | 0.848 ± 0.023 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 212.4 | 0.8 | 20.2 | 14.6 |
| small ResNet, attention pool | Cab Franc | 6.2 | 220.4 | 6.0 | 17.4 |
| small ResNet, attention pool | Chardonnay | 8.6 | 0.2 | 235.8 | 5.4 |
| small ResNet, attention pool | Vidal | 7.6 | 24.4 | 9.4 | 208.6 |
