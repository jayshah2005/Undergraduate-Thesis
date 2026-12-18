# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.900 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.958 ± 0.042 | 0.940 ± 0.049 |
| small ResNet, attention pool | Cab Franc | 0.844 ± 0.064 | 0.893 ± 0.068 |
| small ResNet, attention pool | Chardonnay | 0.978 ± 0.024 | 0.918 ± 0.041 |
| small ResNet, attention pool | Vidal | 0.818 ± 0.029 | 0.858 ± 0.056 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 237.6 | 0.0 | 5.8 | 4.6 |
| small ResNet, attention pool | Cab Franc | 0.4 | 211.0 | 13.6 | 25.0 |
| small ResNet, attention pool | Chardonnay | 0.4 | 0.0 | 244.6 | 5.0 |
| small ResNet, attention pool | Vidal | 15.4 | 27.0 | 3.0 | 204.6 |
