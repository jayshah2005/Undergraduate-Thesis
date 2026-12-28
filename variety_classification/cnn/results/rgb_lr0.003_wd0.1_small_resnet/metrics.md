# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.875 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.880 ± 0.046 | 0.905 ± 0.032 |
| small ResNet, mean pool | Cab Franc | 0.863 ± 0.015 | 0.894 ± 0.022 |
| small ResNet, mean pool | Chardonnay | 0.930 ± 0.010 | 0.869 ± 0.053 |
| small ResNet, mean pool | Vidal | 0.826 ± 0.044 | 0.836 ± 0.025 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 218.2 | 0.6 | 15.4 | 13.8 |
| small ResNet, mean pool | Cab Franc | 4.4 | 215.8 | 10.6 | 19.2 |
| small ResNet, mean pool | Chardonnay | 9.8 | 0.2 | 232.6 | 7.4 |
| small ResNet, mean pool | Vidal | 8.8 | 24.8 | 10.0 | 206.4 |
