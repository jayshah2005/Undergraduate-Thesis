# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.888 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.906 ± 0.030 | 0.896 ± 0.040 |
| small ResNet, attention pool | Cab Franc | 0.901 ± 0.033 | 0.899 ± 0.033 |
| small ResNet, attention pool | Chardonnay | 0.964 ± 0.014 | 0.886 ± 0.037 |
| small ResNet, attention pool | Vidal | 0.781 ± 0.018 | 0.874 ± 0.020 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 224.8 | 1.2 | 10.8 | 11.2 |
| small ResNet, attention pool | Cab Franc | 5.8 | 225.2 | 7.8 | 11.2 |
| small ResNet, attention pool | Chardonnay | 3.2 | 0.0 | 241.0 | 5.8 |
| small ResNet, attention pool | Vidal | 17.4 | 24.6 | 12.8 | 195.2 |
