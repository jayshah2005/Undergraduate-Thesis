# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.879 ± 0.023 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.902 ± 0.064 | 0.929 ± 0.030 |
| small ResNet, mean pool | Cab Franc | 0.847 ± 0.035 | 0.851 ± 0.027 |
| small ResNet, mean pool | Chardonnay | 0.948 ± 0.032 | 0.881 ± 0.054 |
| small ResNet, mean pool | Vidal | 0.819 ± 0.012 | 0.859 ± 0.025 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 223.6 | 3.0 | 13.4 | 8.0 |
| small ResNet, mean pool | Cab Franc | 6.2 | 211.8 | 13.0 | 19.0 |
| small ResNet, mean pool | Chardonnay | 5.6 | 0.6 | 237.0 | 6.8 |
| small ResNet, mean pool | Vidal | 5.2 | 33.6 | 6.4 | 204.8 |
