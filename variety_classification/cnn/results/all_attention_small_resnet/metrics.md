# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.885 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.948 ± 0.040 | 0.916 ± 0.061 |
| small ResNet, attention pool | Cab Franc | 0.811 ± 0.029 | 0.902 ± 0.067 |
| small ResNet, attention pool | Chardonnay | 0.967 ± 0.034 | 0.961 ± 0.026 |
| small ResNet, attention pool | Vidal | 0.815 ± 0.035 | 0.777 ± 0.030 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 235.0 | 0.0 | 4.6 | 8.4 |
| small ResNet, attention pool | Cab Franc | 0.0 | 202.8 | 3.4 | 43.8 |
| small ResNet, attention pool | Chardonnay | 0.2 | 1.6 | 241.8 | 6.4 |
| small ResNet, attention pool | Vidal | 22.2 | 21.8 | 2.2 | 203.8 |
