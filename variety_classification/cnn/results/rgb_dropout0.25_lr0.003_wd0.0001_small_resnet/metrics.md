# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.885 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.878 ± 0.052 | 0.920 ± 0.028 |
| small ResNet, mean pool | Cab Franc | 0.882 ± 0.021 | 0.881 ± 0.039 |
| small ResNet, mean pool | Chardonnay | 0.954 ± 0.008 | 0.873 ± 0.040 |
| small ResNet, mean pool | Vidal | 0.825 ± 0.042 | 0.872 ± 0.024 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 217.8 | 2.8 | 17.6 | 9.8 |
| small ResNet, mean pool | Cab Franc | 5.8 | 220.6 | 8.2 | 15.4 |
| small ResNet, mean pool | Chardonnay | 6.2 | 0.0 | 238.4 | 5.4 |
| small ResNet, mean pool | Vidal | 7.2 | 27.4 | 9.2 | 206.2 |
