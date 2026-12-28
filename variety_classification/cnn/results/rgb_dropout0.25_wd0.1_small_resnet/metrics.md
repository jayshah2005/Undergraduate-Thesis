# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.907 ± 0.007 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.958 ± 0.028 | 0.938 ± 0.037 |
| small ResNet, mean pool | Cab Franc | 0.875 ± 0.018 | 0.896 ± 0.028 |
| small ResNet, mean pool | Chardonnay | 0.960 ± 0.015 | 0.907 ± 0.029 |
| small ResNet, mean pool | Vidal | 0.836 ± 0.016 | 0.889 ± 0.012 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 237.6 | 0.2 | 7.2 | 3.0 |
| small ResNet, mean pool | Cab Franc | 6.2 | 218.8 | 8.8 | 16.2 |
| small ResNet, mean pool | Chardonnay | 3.0 | 0.0 | 240.0 | 7.0 |
| small ResNet, mean pool | Vidal | 6.8 | 25.4 | 8.8 | 209.0 |
