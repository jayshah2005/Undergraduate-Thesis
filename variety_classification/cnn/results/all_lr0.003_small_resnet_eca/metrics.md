# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.888 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.958 ± 0.046 | 0.960 ± 0.052 |
| small ResNet + ECA, mean pool | Cab Franc | 0.820 ± 0.046 | 0.865 ± 0.057 |
| small ResNet + ECA, mean pool | Chardonnay | 0.962 ± 0.051 | 0.955 ± 0.034 |
| small ResNet + ECA, mean pool | Vidal | 0.810 ± 0.093 | 0.793 ± 0.068 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 237.6 | 1.0 | 0.2 | 9.2 |
| small ResNet + ECA, mean pool | Cab Franc | 1.0 | 205.0 | 5.2 | 38.8 |
| small ResNet + ECA, mean pool | Chardonnay | 0.0 | 1.2 | 240.6 | 8.2 |
| small ResNet + ECA, mean pool | Vidal | 9.6 | 31.4 | 6.4 | 202.6 |
