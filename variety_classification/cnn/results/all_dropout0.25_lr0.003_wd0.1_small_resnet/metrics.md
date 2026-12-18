# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.864 ± 0.029 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.902 ± 0.105 | 0.954 ± 0.064 |
| small ResNet, mean pool | Cab Franc | 0.826 ± 0.069 | 0.826 ± 0.114 |
| small ResNet, mean pool | Chardonnay | 0.957 ± 0.023 | 0.940 ± 0.031 |
| small ResNet, mean pool | Vidal | 0.772 ± 0.121 | 0.778 ± 0.101 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 223.6 | 0.2 | 6.2 | 18.0 |
| small ResNet, mean pool | Cab Franc | 1.8 | 206.6 | 4.4 | 37.2 |
| small ResNet, mean pool | Chardonnay | 0.4 | 5.6 | 239.2 | 4.8 |
| small ResNet, mean pool | Vidal | 9.4 | 42.8 | 4.8 | 193.0 |
