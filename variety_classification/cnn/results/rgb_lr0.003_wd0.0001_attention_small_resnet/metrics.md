# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.872 ± 0.027 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.901 ± 0.069 | 0.877 ± 0.037 |
| small ResNet, attention pool | Cab Franc | 0.862 ± 0.046 | 0.869 ± 0.028 |
| small ResNet, attention pool | Chardonnay | 0.931 ± 0.023 | 0.888 ± 0.059 |
| small ResNet, attention pool | Vidal | 0.794 ± 0.050 | 0.856 ± 0.048 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 223.4 | 1.8 | 13.6 | 9.2 |
| small ResNet, attention pool | Cab Franc | 10.4 | 215.6 | 5.4 | 18.6 |
| small ResNet, attention pool | Chardonnay | 10.2 | 1.0 | 232.8 | 6.0 |
| small ResNet, attention pool | Vidal | 10.6 | 29.8 | 11.2 | 198.4 |
