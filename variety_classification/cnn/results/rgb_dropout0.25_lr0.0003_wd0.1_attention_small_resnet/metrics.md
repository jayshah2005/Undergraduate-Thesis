# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.882 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.886 ± 0.048 | 0.915 ± 0.027 |
| small ResNet, attention pool | Cab Franc | 0.875 ± 0.037 | 0.888 ± 0.032 |
| small ResNet, attention pool | Chardonnay | 0.957 ± 0.020 | 0.868 ± 0.043 |
| small ResNet, attention pool | Vidal | 0.808 ± 0.039 | 0.859 ± 0.027 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 219.8 | 3.0 | 16.4 | 8.8 |
| small ResNet, attention pool | Cab Franc | 4.6 | 218.8 | 9.0 | 17.6 |
| small ResNet, attention pool | Chardonnay | 3.8 | 0.4 | 239.2 | 6.6 |
| small ResNet, attention pool | Vidal | 12.0 | 24.4 | 11.6 | 202.0 |
