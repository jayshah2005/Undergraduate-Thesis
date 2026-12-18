# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.863 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.910 ± 0.048 | 0.910 ± 0.081 |
| small ResNet, attention pool | Cab Franc | 0.804 ± 0.053 | 0.846 ± 0.088 |
| small ResNet, attention pool | Chardonnay | 0.963 ± 0.039 | 0.945 ± 0.040 |
| small ResNet, attention pool | Vidal | 0.777 ± 0.028 | 0.769 ± 0.029 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 225.6 | 4.4 | 3.2 | 14.8 |
| small ResNet, attention pool | Cab Franc | 3.2 | 201.0 | 6.6 | 39.2 |
| small ResNet, attention pool | Chardonnay | 1.4 | 3.4 | 240.8 | 4.4 |
| small ResNet, attention pool | Vidal | 19.4 | 31.6 | 4.8 | 194.2 |
