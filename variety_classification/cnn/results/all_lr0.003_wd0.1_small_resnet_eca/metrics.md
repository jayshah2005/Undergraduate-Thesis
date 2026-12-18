# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.883 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.970 ± 0.038 | 0.962 ± 0.025 |
| small ResNet + ECA, mean pool | Cab Franc | 0.806 ± 0.045 | 0.832 ± 0.042 |
| small ResNet + ECA, mean pool | Chardonnay | 0.957 ± 0.038 | 0.971 ± 0.019 |
| small ResNet + ECA, mean pool | Vidal | 0.800 ± 0.024 | 0.775 ± 0.043 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 240.6 | 0.0 | 1.4 | 6.0 |
| small ResNet + ECA, mean pool | Cab Franc | 0.0 | 201.4 | 3.8 | 44.8 |
| small ResNet + ECA, mean pool | Chardonnay | 1.0 | 2.0 | 239.2 | 7.8 |
| small ResNet + ECA, mean pool | Vidal | 8.6 | 39.4 | 2.0 | 200.0 |
