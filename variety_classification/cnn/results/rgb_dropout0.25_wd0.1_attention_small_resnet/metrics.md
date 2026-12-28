# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.877 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.880 ± 0.067 | 0.892 ± 0.038 |
| small ResNet, attention pool | Cab Franc | 0.879 ± 0.036 | 0.896 ± 0.037 |
| small ResNet, attention pool | Chardonnay | 0.946 ± 0.016 | 0.871 ± 0.054 |
| small ResNet, attention pool | Vidal | 0.803 ± 0.030 | 0.855 ± 0.040 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 218.2 | 0.2 | 19.8 | 9.8 |
| small ResNet, attention pool | Cab Franc | 5.4 | 219.8 | 7.0 | 17.8 |
| small ResNet, attention pool | Chardonnay | 6.4 | 0.0 | 236.6 | 7.0 |
| small ResNet, attention pool | Vidal | 14.8 | 25.6 | 8.8 | 200.8 |
