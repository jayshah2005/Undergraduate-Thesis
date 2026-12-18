# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.885 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.938 ± 0.045 | 0.913 ± 0.111 |
| small ResNet, attention pool | Cab Franc | 0.830 ± 0.066 | 0.915 ± 0.061 |
| small ResNet, attention pool | Chardonnay | 0.932 ± 0.051 | 0.975 ± 0.015 |
| small ResNet, attention pool | Vidal | 0.841 ± 0.088 | 0.789 ± 0.101 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 232.6 | 0.0 | 2.8 | 12.6 |
| small ResNet, attention pool | Cab Franc | 5.6 | 207.6 | 1.2 | 35.6 |
| small ResNet, attention pool | Chardonnay | 3.6 | 0.4 | 233.0 | 13.0 |
| small ResNet, attention pool | Vidal | 17.4 | 20.4 | 2.0 | 210.2 |
