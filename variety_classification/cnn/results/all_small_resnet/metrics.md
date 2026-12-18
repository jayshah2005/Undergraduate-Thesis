# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.883 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.923 ± 0.023 | 0.987 ± 0.016 |
| small ResNet, mean pool | Cab Franc | 0.853 ± 0.060 | 0.816 ± 0.069 |
| small ResNet, mean pool | Chardonnay | 0.959 ± 0.045 | 0.928 ± 0.037 |
| small ResNet, mean pool | Vidal | 0.798 ± 0.075 | 0.823 ± 0.050 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 229.0 | 4.4 | 5.8 | 8.8 |
| small ResNet, mean pool | Cab Franc | 0.6 | 213.2 | 5.8 | 30.4 |
| small ResNet, mean pool | Chardonnay | 0.0 | 5.2 | 239.8 | 5.0 |
| small ResNet, mean pool | Vidal | 2.6 | 40.8 | 7.2 | 199.4 |
