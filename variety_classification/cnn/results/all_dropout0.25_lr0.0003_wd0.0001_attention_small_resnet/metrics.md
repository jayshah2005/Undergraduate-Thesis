# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.895 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.939 ± 0.032 | 0.965 ± 0.042 |
| small ResNet, attention pool | Cab Franc | 0.829 ± 0.051 | 0.883 ± 0.055 |
| small ResNet, attention pool | Chardonnay | 0.963 ± 0.024 | 0.938 ± 0.050 |
| small ResNet, attention pool | Vidal | 0.848 ± 0.058 | 0.806 ± 0.025 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 232.8 | 0.2 | 7.4 | 7.6 |
| small ResNet, attention pool | Cab Franc | 0.6 | 207.2 | 7.0 | 35.2 |
| small ResNet, attention pool | Chardonnay | 0.2 | 0.6 | 240.8 | 8.4 |
| small ResNet, attention pool | Vidal | 8.0 | 27.8 | 2.2 | 212.0 |
