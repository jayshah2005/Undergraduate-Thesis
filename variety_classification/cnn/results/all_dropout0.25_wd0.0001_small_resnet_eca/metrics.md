# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.901 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.973 ± 0.024 | 0.979 ± 0.031 |
| small ResNet + ECA, mean pool | Cab Franc | 0.876 ± 0.061 | 0.851 ± 0.058 |
| small ResNet + ECA, mean pool | Chardonnay | 0.918 ± 0.070 | 0.990 ± 0.010 |
| small ResNet + ECA, mean pool | Vidal | 0.836 ± 0.044 | 0.807 ± 0.066 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 241.4 | 0.4 | 0.6 | 5.6 |
| small ResNet + ECA, mean pool | Cab Franc | 1.2 | 219.0 | 1.0 | 28.8 |
| small ResNet + ECA, mean pool | Chardonnay | 0.2 | 3.2 | 229.6 | 17.0 |
| small ResNet + ECA, mean pool | Vidal | 4.0 | 36.4 | 0.6 | 209.0 |
