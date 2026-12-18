# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.876 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.952 ± 0.030 | 0.955 ± 0.033 |
| small ResNet, attention pool | Cab Franc | 0.838 ± 0.059 | 0.797 ± 0.071 |
| small ResNet, attention pool | Chardonnay | 0.938 ± 0.017 | 0.950 ± 0.050 |
| small ResNet, attention pool | Vidal | 0.777 ± 0.080 | 0.831 ± 0.091 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 236.2 | 2.6 | 3.0 | 6.2 |
| small ResNet, attention pool | Cab Franc | 1.6 | 209.6 | 6.0 | 32.8 |
| small ResNet, attention pool | Chardonnay | 5.4 | 5.6 | 234.6 | 4.4 |
| small ResNet, attention pool | Vidal | 4.4 | 47.6 | 3.8 | 194.2 |
