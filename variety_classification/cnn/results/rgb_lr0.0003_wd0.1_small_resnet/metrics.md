# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.899 ± 0.029 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.927 ± 0.042 | 0.912 ± 0.033 |
| small ResNet, mean pool | Cab Franc | 0.905 ± 0.025 | 0.895 ± 0.045 |
| small ResNet, mean pool | Chardonnay | 0.964 ± 0.007 | 0.912 ± 0.031 |
| small ResNet, mean pool | Vidal | 0.802 ± 0.073 | 0.878 ± 0.055 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 229.8 | 1.8 | 8.4 | 8.0 |
| small ResNet, mean pool | Cab Franc | 4.8 | 226.2 | 5.0 | 14.0 |
| small ResNet, mean pool | Chardonnay | 3.4 | 0.0 | 241.0 | 5.6 |
| small ResNet, mean pool | Vidal | 14.0 | 25.4 | 10.2 | 200.4 |
