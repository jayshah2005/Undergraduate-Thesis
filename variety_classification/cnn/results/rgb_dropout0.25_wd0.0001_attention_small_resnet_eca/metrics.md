# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.881 ± 0.008 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.902 ± 0.025 | 0.891 ± 0.019 |
| small ResNet + ECA, attention pool | Cab Franc | 0.871 ± 0.039 | 0.895 ± 0.030 |
| small ResNet + ECA, attention pool | Chardonnay | 0.944 ± 0.014 | 0.872 ± 0.038 |
| small ResNet + ECA, attention pool | Vidal | 0.806 ± 0.034 | 0.869 ± 0.018 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 223.8 | 1.0 | 16.0 | 7.2 |
| small ResNet + ECA, attention pool | Cab Franc | 5.8 | 217.8 | 9.2 | 17.2 |
| small ResNet + ECA, attention pool | Chardonnay | 7.6 | 0.4 | 236.0 | 6.0 |
| small ResNet + ECA, attention pool | Vidal | 14.0 | 24.4 | 10.0 | 201.6 |
