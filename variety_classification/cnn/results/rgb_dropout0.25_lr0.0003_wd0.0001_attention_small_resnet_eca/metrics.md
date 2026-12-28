# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.880 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.886 ± 0.020 | 0.923 ± 0.013 |
| small ResNet + ECA, attention pool | Cab Franc | 0.871 ± 0.024 | 0.880 ± 0.038 |
| small ResNet + ECA, attention pool | Chardonnay | 0.959 ± 0.012 | 0.856 ± 0.018 |
| small ResNet + ECA, attention pool | Vidal | 0.803 ± 0.049 | 0.868 ± 0.026 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 219.8 | 1.0 | 20.4 | 6.8 |
| small ResNet + ECA, attention pool | Cab Franc | 5.2 | 217.8 | 9.0 | 18.0 |
| small ResNet + ECA, attention pool | Chardonnay | 4.2 | 0.0 | 239.8 | 6.0 |
| small ResNet + ECA, attention pool | Vidal | 9.0 | 29.0 | 11.2 | 200.8 |
