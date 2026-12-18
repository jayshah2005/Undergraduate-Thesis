# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.876 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.954 ± 0.038 | 0.905 ± 0.061 |
| small ResNet, attention pool | Cab Franc | 0.791 ± 0.053 | 0.884 ± 0.049 |
| small ResNet, attention pool | Chardonnay | 0.986 ± 0.007 | 0.932 ± 0.071 |
| small ResNet, attention pool | Vidal | 0.774 ± 0.020 | 0.795 ± 0.082 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 236.6 | 0.0 | 7.2 | 4.2 |
| small ResNet, attention pool | Cab Franc | 0.8 | 197.8 | 6.8 | 44.6 |
| small ResNet, attention pool | Chardonnay | 0.0 | 0.0 | 246.6 | 3.4 |
| small ResNet, attention pool | Vidal | 24.6 | 26.4 | 5.4 | 193.6 |
