# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.888 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.940 ± 0.042 | 0.978 ± 0.032 |
| small ResNet + ECA, attention pool | Cab Franc | 0.827 ± 0.041 | 0.852 ± 0.070 |
| small ResNet + ECA, attention pool | Chardonnay | 0.958 ± 0.016 | 0.974 ± 0.013 |
| small ResNet + ECA, attention pool | Vidal | 0.828 ± 0.055 | 0.769 ± 0.048 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 233.2 | 0.0 | 1.0 | 13.8 |
| small ResNet + ECA, attention pool | Cab Franc | 0.0 | 206.8 | 4.4 | 38.8 |
| small ResNet + ECA, attention pool | Chardonnay | 0.0 | 0.4 | 239.6 | 10.0 |
| small ResNet + ECA, attention pool | Vidal | 5.6 | 36.4 | 1.0 | 207.0 |
