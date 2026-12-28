# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.887 ± 0.005 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.923 ± 0.020 | 0.925 ± 0.035 |
| small ResNet + ECA, attention pool | Cab Franc | 0.877 ± 0.026 | 0.880 ± 0.024 |
| small ResNet + ECA, attention pool | Chardonnay | 0.958 ± 0.013 | 0.874 ± 0.022 |
| small ResNet + ECA, attention pool | Vidal | 0.792 ± 0.032 | 0.874 ± 0.008 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 229.0 | 1.2 | 11.4 | 6.4 |
| small ResNet + ECA, attention pool | Cab Franc | 5.8 | 219.2 | 8.2 | 16.8 |
| small ResNet + ECA, attention pool | Chardonnay | 4.8 | 0.4 | 239.4 | 5.4 |
| small ResNet + ECA, attention pool | Vidal | 8.4 | 28.6 | 15.0 | 198.0 |
