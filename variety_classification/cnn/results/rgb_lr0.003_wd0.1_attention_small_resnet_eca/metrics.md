# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.847 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.804 ± 0.102 | 0.893 ± 0.030 |
| small ResNet + ECA, attention pool | Cab Franc | 0.860 ± 0.026 | 0.866 ± 0.020 |
| small ResNet + ECA, attention pool | Chardonnay | 0.958 ± 0.018 | 0.816 ± 0.053 |
| small ResNet + ECA, attention pool | Vidal | 0.767 ± 0.057 | 0.833 ± 0.034 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 199.4 | 1.2 | 32.6 | 14.8 |
| small ResNet + ECA, attention pool | Cab Franc | 9.0 | 215.0 | 7.6 | 18.4 |
| small ResNet + ECA, attention pool | Chardonnay | 4.4 | 0.0 | 239.6 | 6.0 |
| small ResNet + ECA, attention pool | Vidal | 11.2 | 32.2 | 14.8 | 191.8 |
