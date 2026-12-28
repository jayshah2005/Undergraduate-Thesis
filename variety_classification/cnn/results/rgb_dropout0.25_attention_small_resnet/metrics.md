# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.876 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.892 ± 0.032 | 0.921 ± 0.018 |
| small ResNet, attention pool | Cab Franc | 0.854 ± 0.039 | 0.869 ± 0.041 |
| small ResNet, attention pool | Chardonnay | 0.961 ± 0.005 | 0.883 ± 0.032 |
| small ResNet, attention pool | Vidal | 0.798 ± 0.033 | 0.833 ± 0.045 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 221.2 | 0.6 | 13.4 | 12.8 |
| small ResNet, attention pool | Cab Franc | 4.4 | 213.6 | 10.0 | 22.0 |
| small ResNet, attention pool | Chardonnay | 4.2 | 0.2 | 240.2 | 5.4 |
| small ResNet, attention pool | Vidal | 10.4 | 31.6 | 8.6 | 199.4 |
