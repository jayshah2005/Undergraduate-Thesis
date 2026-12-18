# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.874 ± 0.008 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.915 ± 0.051 | 0.957 ± 0.051 |
| small ResNet + ECA, attention pool | Cab Franc | 0.822 ± 0.060 | 0.861 ± 0.074 |
| small ResNet + ECA, attention pool | Chardonnay | 0.946 ± 0.045 | 0.929 ± 0.032 |
| small ResNet + ECA, attention pool | Vidal | 0.814 ± 0.094 | 0.770 ± 0.033 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 226.8 | 0.4 | 10.8 | 10.0 |
| small ResNet + ECA, attention pool | Cab Franc | 0.4 | 205.4 | 4.4 | 39.8 |
| small ResNet + ECA, attention pool | Chardonnay | 0.0 | 1.8 | 236.6 | 11.6 |
| small ResNet + ECA, attention pool | Vidal | 10.6 | 33.0 | 3.0 | 203.4 |
