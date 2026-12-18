# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.893 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.940 ± 0.042 | 0.992 ± 0.015 |
| small ResNet + ECA, mean pool | Cab Franc | 0.858 ± 0.044 | 0.832 ± 0.029 |
| small ResNet + ECA, mean pool | Chardonnay | 0.958 ± 0.038 | 0.957 ± 0.024 |
| small ResNet + ECA, mean pool | Vidal | 0.818 ± 0.041 | 0.809 ± 0.058 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 233.2 | 0.2 | 7.8 | 6.8 |
| small ResNet + ECA, mean pool | Cab Franc | 0.0 | 214.4 | 1.4 | 34.2 |
| small ResNet + ECA, mean pool | Chardonnay | 0.6 | 1.0 | 239.6 | 8.8 |
| small ResNet + ECA, mean pool | Vidal | 1.2 | 42.8 | 1.6 | 204.4 |
