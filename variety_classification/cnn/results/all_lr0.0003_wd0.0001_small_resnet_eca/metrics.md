# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.879 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.981 ± 0.017 | 0.943 ± 0.037 |
| small ResNet + ECA, mean pool | Cab Franc | 0.786 ± 0.035 | 0.824 ± 0.027 |
| small ResNet + ECA, mean pool | Chardonnay | 0.970 ± 0.017 | 0.956 ± 0.015 |
| small ResNet + ECA, mean pool | Vidal | 0.779 ± 0.024 | 0.790 ± 0.043 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 243.4 | 0.0 | 2.2 | 2.4 |
| small ResNet + ECA, mean pool | Cab Franc | 0.0 | 196.4 | 8.2 | 45.4 |
| small ResNet + ECA, mean pool | Chardonnay | 2.6 | 0.4 | 242.4 | 4.6 |
| small ResNet + ECA, mean pool | Vidal | 12.6 | 41.8 | 0.8 | 194.8 |
