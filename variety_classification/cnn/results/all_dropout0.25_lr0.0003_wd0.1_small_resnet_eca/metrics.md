# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.898 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.968 ± 0.042 | 0.959 ± 0.020 |
| small ResNet + ECA, mean pool | Cab Franc | 0.816 ± 0.035 | 0.910 ± 0.075 |
| small ResNet + ECA, mean pool | Chardonnay | 0.958 ± 0.065 | 0.909 ± 0.086 |
| small ResNet + ECA, mean pool | Vidal | 0.850 ± 0.075 | 0.839 ± 0.070 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 240.0 | 0.0 | 5.6 | 2.4 |
| small ResNet + ECA, mean pool | Cab Franc | 0.0 | 204.0 | 15.4 | 30.6 |
| small ResNet + ECA, mean pool | Chardonnay | 0.0 | 0.0 | 239.6 | 10.4 |
| small ResNet + ECA, mean pool | Vidal | 10.4 | 21.6 | 5.6 | 212.4 |
