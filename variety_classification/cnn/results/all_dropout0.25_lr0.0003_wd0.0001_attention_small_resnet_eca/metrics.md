# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.882 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.934 ± 0.059 | 0.983 ± 0.014 |
| small ResNet + ECA, attention pool | Cab Franc | 0.823 ± 0.066 | 0.817 ± 0.009 |
| small ResNet + ECA, attention pool | Chardonnay | 0.973 ± 0.026 | 0.960 ± 0.059 |
| small ResNet + ECA, attention pool | Vidal | 0.798 ± 0.023 | 0.783 ± 0.054 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 231.6 | 0.2 | 3.6 | 12.6 |
| small ResNet + ECA, attention pool | Cab Franc | 0.0 | 205.8 | 6.6 | 37.6 |
| small ResNet + ECA, attention pool | Chardonnay | 0.0 | 0.4 | 243.2 | 6.4 |
| small ResNet + ECA, attention pool | Vidal | 4.0 | 45.6 | 1.0 | 199.4 |
