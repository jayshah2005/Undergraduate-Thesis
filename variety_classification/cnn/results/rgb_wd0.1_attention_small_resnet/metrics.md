# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.867 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.879 ± 0.067 | 0.891 ± 0.029 |
| small ResNet, attention pool | Cab Franc | 0.865 ± 0.025 | 0.879 ± 0.024 |
| small ResNet, attention pool | Chardonnay | 0.938 ± 0.028 | 0.853 ± 0.062 |
| small ResNet, attention pool | Vidal | 0.787 ± 0.036 | 0.853 ± 0.016 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 218.0 | 2.4 | 18.2 | 9.4 |
| small ResNet, attention pool | Cab Franc | 6.2 | 216.2 | 9.8 | 17.8 |
| small ResNet, attention pool | Chardonnay | 8.6 | 0.0 | 234.6 | 6.8 |
| small ResNet, attention pool | Vidal | 12.0 | 27.6 | 13.6 | 196.8 |
