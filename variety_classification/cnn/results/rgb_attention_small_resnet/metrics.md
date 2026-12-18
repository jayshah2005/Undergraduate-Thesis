# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.880 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.901 ± 0.030 | 0.910 ± 0.028 |
| small ResNet, attention pool | Cab Franc | 0.872 ± 0.022 | 0.882 ± 0.056 |
| small ResNet, attention pool | Chardonnay | 0.954 ± 0.020 | 0.876 ± 0.039 |
| small ResNet, attention pool | Vidal | 0.793 ± 0.085 | 0.857 ± 0.015 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 223.4 | 1.8 | 14.6 | 8.2 |
| small ResNet, attention pool | Cab Franc | 6.4 | 218.0 | 7.0 | 18.6 |
| small ResNet, attention pool | Chardonnay | 5.0 | 0.2 | 238.6 | 6.2 |
| small ResNet, attention pool | Vidal | 10.8 | 28.2 | 12.8 | 198.2 |
