# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.888 ± 0.004 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.933 ± 0.025 | 0.962 ± 0.015 |
| small ResNet, attention pool | Cab Franc | 0.863 ± 0.051 | 0.841 ± 0.020 |
| small ResNet, attention pool | Chardonnay | 0.963 ± 0.026 | 0.935 ± 0.045 |
| small ResNet, attention pool | Vidal | 0.794 ± 0.019 | 0.820 ± 0.036 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 231.4 | 0.0 | 7.4 | 9.2 |
| small ResNet, attention pool | Cab Franc | 0.0 | 215.8 | 5.4 | 28.8 |
| small ResNet, attention pool | Chardonnay | 0.0 | 3.2 | 240.8 | 6.0 |
| small ResNet, attention pool | Vidal | 9.2 | 38.0 | 4.4 | 198.4 |
