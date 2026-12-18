# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.888 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.936 ± 0.025 | 0.935 ± 0.056 |
| small ResNet, attention pool | Cab Franc | 0.855 ± 0.035 | 0.866 ± 0.058 |
| small ResNet, attention pool | Chardonnay | 0.954 ± 0.064 | 0.928 ± 0.040 |
| small ResNet, attention pool | Vidal | 0.806 ± 0.032 | 0.829 ± 0.048 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 232.2 | 0.0 | 9.0 | 6.8 |
| small ResNet, attention pool | Cab Franc | 0.2 | 213.8 | 4.4 | 31.6 |
| small ResNet, attention pool | Chardonnay | 0.2 | 7.6 | 238.4 | 3.8 |
| small ResNet, attention pool | Vidal | 16.6 | 26.0 | 5.8 | 201.6 |
