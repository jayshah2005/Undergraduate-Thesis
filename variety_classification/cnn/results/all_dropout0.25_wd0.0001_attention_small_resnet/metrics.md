# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.893 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.924 ± 0.075 | 0.947 ± 0.073 |
| small ResNet, attention pool | Cab Franc | 0.879 ± 0.062 | 0.864 ± 0.065 |
| small ResNet, attention pool | Chardonnay | 0.974 ± 0.018 | 0.954 ± 0.019 |
| small ResNet, attention pool | Vidal | 0.794 ± 0.057 | 0.825 ± 0.065 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 229.2 | 0.2 | 6.4 | 12.2 |
| small ResNet, attention pool | Cab Franc | 0.6 | 219.8 | 2.4 | 27.2 |
| small ResNet, attention pool | Chardonnay | 1.2 | 0.6 | 243.6 | 4.6 |
| small ResNet, attention pool | Vidal | 12.6 | 35.8 | 3.0 | 198.6 |
