# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.881 ± 0.035 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.872 ± 0.097 | 0.915 ± 0.023 |
| small ResNet, attention pool | Cab Franc | 0.872 ± 0.030 | 0.896 ± 0.045 |
| small ResNet, attention pool | Chardonnay | 0.941 ± 0.019 | 0.857 ± 0.068 |
| small ResNet, attention pool | Vidal | 0.841 ± 0.066 | 0.868 ± 0.029 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 216.2 | 1.2 | 21.6 | 9.0 |
| small ResNet, attention pool | Cab Franc | 4.8 | 218.0 | 11.6 | 15.6 |
| small ResNet, attention pool | Chardonnay | 6.6 | 0.8 | 235.2 | 7.4 |
| small ResNet, attention pool | Vidal | 8.4 | 24.0 | 7.4 | 210.2 |
