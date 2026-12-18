# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.899 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.955 ± 0.030 | 0.979 ± 0.021 |
| small ResNet + ECA, attention pool | Cab Franc | 0.843 ± 0.051 | 0.836 ± 0.018 |
| small ResNet + ECA, attention pool | Chardonnay | 0.991 ± 0.009 | 0.953 ± 0.054 |
| small ResNet + ECA, attention pool | Vidal | 0.809 ± 0.017 | 0.835 ± 0.045 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 236.8 | 0.2 | 4.2 | 6.8 |
| small ResNet + ECA, attention pool | Cab Franc | 0.2 | 210.8 | 7.4 | 31.6 |
| small ResNet + ECA, attention pool | Chardonnay | 0.0 | 0.0 | 247.8 | 2.2 |
| small ResNet + ECA, attention pool | Vidal | 5.0 | 41.4 | 1.4 | 202.2 |
