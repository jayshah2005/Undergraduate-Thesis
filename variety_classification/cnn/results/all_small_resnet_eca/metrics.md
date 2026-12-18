# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.880 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.915 ± 0.089 | 0.967 ± 0.071 |
| small ResNet + ECA, mean pool | Cab Franc | 0.840 ± 0.104 | 0.841 ± 0.101 |
| small ResNet + ECA, mean pool | Chardonnay | 0.917 ± 0.068 | 0.975 ± 0.030 |
| small ResNet + ECA, mean pool | Vidal | 0.850 ± 0.075 | 0.795 ± 0.070 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 226.8 | 3.8 | 2.6 | 14.8 |
| small ResNet + ECA, mean pool | Cab Franc | 1.4 | 210.0 | 3.2 | 35.4 |
| small ResNet + ECA, mean pool | Chardonnay | 3.2 | 9.4 | 229.2 | 8.2 |
| small ResNet + ECA, mean pool | Vidal | 5.0 | 32.0 | 0.4 | 212.6 |
