# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.880 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.900 ± 0.055 | 0.906 ± 0.010 |
| small ResNet + ECA, attention pool | Cab Franc | 0.879 ± 0.026 | 0.872 ± 0.033 |
| small ResNet + ECA, attention pool | Chardonnay | 0.959 ± 0.008 | 0.885 ± 0.048 |
| small ResNet + ECA, attention pool | Vidal | 0.780 ± 0.027 | 0.856 ± 0.009 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 223.2 | 1.0 | 14.2 | 9.6 |
| small ResNet + ECA, attention pool | Cab Franc | 5.2 | 219.8 | 7.4 | 17.6 |
| small ResNet + ECA, attention pool | Chardonnay | 4.6 | 0.0 | 239.8 | 5.6 |
| small ResNet + ECA, attention pool | Vidal | 13.4 | 31.4 | 10.2 | 195.0 |
