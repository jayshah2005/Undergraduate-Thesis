# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.900 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.940 ± 0.049 | 0.969 ± 0.023 |
| small ResNet + ECA, attention pool | Cab Franc | 0.919 ± 0.049 | 0.828 ± 0.029 |
| small ResNet + ECA, attention pool | Chardonnay | 0.950 ± 0.040 | 0.959 ± 0.027 |
| small ResNet + ECA, attention pool | Vidal | 0.794 ± 0.017 | 0.864 ± 0.086 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 233.0 | 0.2 | 6.2 | 8.6 |
| small ResNet + ECA, attention pool | Cab Franc | 0.2 | 229.8 | 3.0 | 17.0 |
| small ResNet + ECA, attention pool | Chardonnay | 0.8 | 4.2 | 237.4 | 7.6 |
| small ResNet + ECA, attention pool | Vidal | 6.6 | 43.8 | 1.2 | 198.4 |
