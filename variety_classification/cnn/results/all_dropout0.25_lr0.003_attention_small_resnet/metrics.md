# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.874 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.914 ± 0.042 | 0.957 ± 0.037 |
| small ResNet, attention pool | Cab Franc | 0.836 ± 0.044 | 0.810 ± 0.045 |
| small ResNet, attention pool | Chardonnay | 0.968 ± 0.015 | 0.958 ± 0.015 |
| small ResNet, attention pool | Vidal | 0.778 ± 0.023 | 0.784 ± 0.063 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 226.6 | 3.8 | 5.8 | 11.8 |
| small ResNet, attention pool | Cab Franc | 1.6 | 209.0 | 2.2 | 37.2 |
| small ResNet, attention pool | Chardonnay | 0.0 | 2.2 | 242.0 | 5.8 |
| small ResNet, attention pool | Vidal | 9.2 | 43.6 | 2.6 | 194.6 |
