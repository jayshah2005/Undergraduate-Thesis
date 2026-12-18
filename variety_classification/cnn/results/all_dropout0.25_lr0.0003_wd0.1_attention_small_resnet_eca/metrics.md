# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.900 ± 0.008 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.966 ± 0.027 | 0.985 ± 0.010 |
| small ResNet + ECA, attention pool | Cab Franc | 0.847 ± 0.037 | 0.821 ± 0.022 |
| small ResNet + ECA, attention pool | Chardonnay | 0.988 ± 0.009 | 0.947 ± 0.040 |
| small ResNet + ECA, attention pool | Vidal | 0.798 ± 0.023 | 0.850 ± 0.043 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 239.6 | 0.2 | 6.4 | 1.8 |
| small ResNet + ECA, attention pool | Cab Franc | 0.2 | 211.8 | 6.4 | 31.6 |
| small ResNet + ECA, attention pool | Chardonnay | 0.2 | 0.6 | 247.0 | 2.2 |
| small ResNet + ECA, attention pool | Vidal | 3.4 | 45.6 | 1.6 | 199.4 |
