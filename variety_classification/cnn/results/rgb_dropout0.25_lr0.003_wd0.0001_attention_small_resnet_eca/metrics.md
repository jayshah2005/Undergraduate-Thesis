# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.880 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.905 ± 0.030 | 0.924 ± 0.023 |
| small ResNet + ECA, attention pool | Cab Franc | 0.874 ± 0.043 | 0.857 ± 0.031 |
| small ResNet + ECA, attention pool | Chardonnay | 0.954 ± 0.017 | 0.870 ± 0.037 |
| small ResNet + ECA, attention pool | Vidal | 0.787 ± 0.024 | 0.875 ± 0.027 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 224.4 | 3.8 | 14.4 | 5.4 |
| small ResNet + ECA, attention pool | Cab Franc | 5.6 | 218.4 | 9.0 | 17.0 |
| small ResNet + ECA, attention pool | Chardonnay | 5.0 | 0.6 | 238.6 | 5.8 |
| small ResNet + ECA, attention pool | Vidal | 8.0 | 32.4 | 12.8 | 196.8 |
