# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.909 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.955 ± 0.028 | 0.970 ± 0.025 |
| small ResNet + ECA, attention pool | Cab Franc | 0.916 ± 0.054 | 0.849 ± 0.061 |
| small ResNet + ECA, attention pool | Chardonnay | 0.957 ± 0.037 | 0.960 ± 0.037 |
| small ResNet + ECA, attention pool | Vidal | 0.810 ± 0.064 | 0.877 ± 0.063 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 236.8 | 0.0 | 4.4 | 6.8 |
| small ResNet + ECA, attention pool | Cab Franc | 0.2 | 229.0 | 3.8 | 17.0 |
| small ResNet + ECA, attention pool | Chardonnay | 0.4 | 4.4 | 239.2 | 6.0 |
| small ResNet + ECA, attention pool | Vidal | 6.8 | 38.2 | 2.4 | 202.6 |
