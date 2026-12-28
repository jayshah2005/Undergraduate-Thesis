# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.908 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.951 ± 0.044 | 0.922 ± 0.042 |
| small ResNet, mean pool | Cab Franc | 0.913 ± 0.020 | 0.899 ± 0.018 |
| small ResNet, mean pool | Chardonnay | 0.959 ± 0.010 | 0.916 ± 0.023 |
| small ResNet, mean pool | Vidal | 0.810 ± 0.039 | 0.894 ± 0.016 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 235.8 | 0.0 | 8.4 | 3.8 |
| small ResNet, mean pool | Cab Franc | 3.0 | 228.2 | 4.8 | 14.0 |
| small ResNet, mean pool | Chardonnay | 3.8 | 0.2 | 239.8 | 6.2 |
| small ResNet, mean pool | Vidal | 13.2 | 25.4 | 9.0 | 202.4 |
