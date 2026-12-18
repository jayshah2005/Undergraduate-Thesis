# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.868 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.917 ± 0.060 | 0.984 ± 0.025 |
| small ResNet, attention pool | Cab Franc | 0.801 ± 0.039 | 0.817 ± 0.032 |
| small ResNet, attention pool | Chardonnay | 0.958 ± 0.013 | 0.952 ± 0.027 |
| small ResNet, attention pool | Vidal | 0.797 ± 0.031 | 0.743 ± 0.052 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 227.4 | 0.2 | 8.2 | 12.2 |
| small ResNet, attention pool | Cab Franc | 0.2 | 200.2 | 1.2 | 48.4 |
| small ResNet, attention pool | Chardonnay | 0.4 | 0.6 | 239.4 | 9.6 |
| small ResNet, attention pool | Vidal | 3.4 | 44.6 | 2.8 | 199.2 |
