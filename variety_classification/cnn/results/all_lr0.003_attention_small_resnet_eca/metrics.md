# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.880 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.945 ± 0.072 | 0.906 ± 0.099 |
| small ResNet + ECA, attention pool | Cab Franc | 0.807 ± 0.020 | 0.875 ± 0.070 |
| small ResNet + ECA, attention pool | Chardonnay | 0.986 ± 0.014 | 0.947 ± 0.066 |
| small ResNet + ECA, attention pool | Vidal | 0.781 ± 0.020 | 0.799 ± 0.040 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 234.4 | 0.0 | 6.8 | 6.8 |
| small ResNet + ECA, attention pool | Cab Franc | 6.2 | 201.8 | 2.0 | 40.0 |
| small ResNet + ECA, attention pool | Chardonnay | 0.2 | 0.2 | 246.6 | 3.0 |
| small ResNet + ECA, attention pool | Vidal | 19.2 | 29.6 | 6.0 | 195.2 |
