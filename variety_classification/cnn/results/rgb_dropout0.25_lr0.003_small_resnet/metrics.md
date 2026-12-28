# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.887 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.889 ± 0.054 | 0.942 ± 0.020 |
| small ResNet, mean pool | Cab Franc | 0.880 ± 0.023 | 0.877 ± 0.029 |
| small ResNet, mean pool | Chardonnay | 0.954 ± 0.016 | 0.866 ± 0.029 |
| small ResNet, mean pool | Vidal | 0.826 ± 0.077 | 0.873 ± 0.024 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 220.4 | 2.4 | 18.6 | 6.6 |
| small ResNet, mean pool | Cab Franc | 4.0 | 220.0 | 7.0 | 19.0 |
| small ResNet, mean pool | Chardonnay | 5.2 | 1.4 | 238.4 | 5.0 |
| small ResNet, mean pool | Vidal | 4.4 | 27.4 | 11.6 | 206.6 |
