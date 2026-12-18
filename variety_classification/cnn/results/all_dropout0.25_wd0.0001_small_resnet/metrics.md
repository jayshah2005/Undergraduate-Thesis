# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.894 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.940 ± 0.021 | 0.968 ± 0.045 |
| small ResNet, mean pool | Cab Franc | 0.868 ± 0.059 | 0.837 ± 0.042 |
| small ResNet, mean pool | Chardonnay | 0.958 ± 0.028 | 0.960 ± 0.034 |
| small ResNet, mean pool | Vidal | 0.810 ± 0.027 | 0.822 ± 0.044 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 233.0 | 0.6 | 7.0 | 7.4 |
| small ResNet, mean pool | Cab Franc | 0.8 | 217.0 | 1.2 | 31.0 |
| small ResNet, mean pool | Chardonnay | 0.0 | 4.2 | 239.6 | 6.2 |
| small ResNet, mean pool | Vidal | 7.2 | 38.4 | 2.0 | 202.4 |
