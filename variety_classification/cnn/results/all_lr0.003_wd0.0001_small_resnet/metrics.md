# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.870 ± 0.034 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.965 ± 0.033 | 0.912 ± 0.110 |
| small ResNet, mean pool | Cab Franc | 0.855 ± 0.051 | 0.853 ± 0.097 |
| small ResNet, mean pool | Chardonnay | 0.893 ± 0.074 | 0.944 ± 0.046 |
| small ResNet, mean pool | Vidal | 0.768 ± 0.063 | 0.797 ± 0.071 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 239.4 | 0.0 | 4.8 | 3.8 |
| small ResNet, mean pool | Cab Franc | 2.2 | 213.8 | 2.2 | 31.8 |
| small ResNet, mean pool | Chardonnay | 4.2 | 8.2 | 223.2 | 14.4 |
| small ResNet, mean pool | Vidal | 19.6 | 32.2 | 6.2 | 192.0 |
