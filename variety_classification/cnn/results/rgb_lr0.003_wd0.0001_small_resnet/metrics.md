# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.880 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.904 ± 0.039 | 0.897 ± 0.031 |
| small ResNet, mean pool | Cab Franc | 0.874 ± 0.027 | 0.875 ± 0.053 |
| small ResNet, mean pool | Chardonnay | 0.942 ± 0.025 | 0.881 ± 0.023 |
| small ResNet, mean pool | Vidal | 0.801 ± 0.035 | 0.870 ± 0.025 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 224.2 | 4.8 | 12.2 | 6.8 |
| small ResNet, mean pool | Cab Franc | 6.4 | 218.6 | 7.4 | 17.6 |
| small ResNet, mean pool | Chardonnay | 8.6 | 0.4 | 235.4 | 5.6 |
| small ResNet, mean pool | Vidal | 10.8 | 26.8 | 12.2 | 200.2 |
