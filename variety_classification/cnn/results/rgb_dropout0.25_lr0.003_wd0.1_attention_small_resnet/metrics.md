# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.857 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.852 ± 0.051 | 0.883 ± 0.044 |
| small ResNet, attention pool | Cab Franc | 0.847 ± 0.038 | 0.885 ± 0.040 |
| small ResNet, attention pool | Chardonnay | 0.938 ± 0.012 | 0.846 ± 0.055 |
| small ResNet, attention pool | Vidal | 0.791 ± 0.075 | 0.828 ± 0.049 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 211.2 | 3.8 | 18.4 | 14.6 |
| small ResNet, attention pool | Cab Franc | 6.8 | 211.8 | 10.2 | 21.2 |
| small ResNet, attention pool | Chardonnay | 8.6 | 0.0 | 234.6 | 6.8 |
| small ResNet, attention pool | Vidal | 12.6 | 24.4 | 15.2 | 197.8 |
