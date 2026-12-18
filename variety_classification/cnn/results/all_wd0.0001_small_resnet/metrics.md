# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.889 ± 0.026 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.959 ± 0.037 | 0.932 ± 0.076 |
| small ResNet, mean pool | Cab Franc | 0.811 ± 0.073 | 0.897 ± 0.068 |
| small ResNet, mean pool | Chardonnay | 0.960 ± 0.034 | 0.968 ± 0.021 |
| small ResNet, mean pool | Vidal | 0.827 ± 0.031 | 0.782 ± 0.057 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 237.8 | 0.0 | 3.8 | 6.4 |
| small ResNet, mean pool | Cab Franc | 1.2 | 202.8 | 3.2 | 42.8 |
| small ResNet, mean pool | Chardonnay | 0.4 | 0.0 | 240.0 | 9.6 |
| small ResNet, mean pool | Vidal | 16.8 | 25.4 | 1.0 | 206.8 |
