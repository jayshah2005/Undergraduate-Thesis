# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.879 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.920 ± 0.057 | 0.923 ± 0.062 |
| small ResNet, attention pool | Cab Franc | 0.854 ± 0.033 | 0.854 ± 0.062 |
| small ResNet, attention pool | Chardonnay | 0.938 ± 0.069 | 0.942 ± 0.046 |
| small ResNet, attention pool | Vidal | 0.803 ± 0.014 | 0.808 ± 0.047 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 228.2 | 0.0 | 9.8 | 10.0 |
| small ResNet, attention pool | Cab Franc | 1.0 | 213.6 | 3.6 | 31.8 |
| small ResNet, attention pool | Chardonnay | 0.2 | 8.6 | 234.6 | 6.6 |
| small ResNet, attention pool | Vidal | 18.4 | 29.0 | 1.8 | 200.8 |
