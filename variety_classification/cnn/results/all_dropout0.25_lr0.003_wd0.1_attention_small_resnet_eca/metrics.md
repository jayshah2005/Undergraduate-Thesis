# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.861 ± 0.022 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.909 ± 0.044 | 0.953 ± 0.058 |
| small ResNet + ECA, attention pool | Cab Franc | 0.820 ± 0.048 | 0.835 ± 0.081 |
| small ResNet + ECA, attention pool | Chardonnay | 0.929 ± 0.025 | 0.952 ± 0.053 |
| small ResNet + ECA, attention pool | Vidal | 0.787 ± 0.050 | 0.731 ± 0.032 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 225.4 | 0.0 | 6.8 | 15.8 |
| small ResNet + ECA, attention pool | Cab Franc | 1.4 | 205.0 | 1.0 | 42.6 |
| small ResNet + ECA, attention pool | Chardonnay | 0.0 | 3.8 | 232.2 | 14.0 |
| small ResNet + ECA, attention pool | Vidal | 10.4 | 38.4 | 4.4 | 196.8 |
