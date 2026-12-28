# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.890 ± 0.029 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.907 ± 0.040 | 0.915 ± 0.027 |
| small ResNet, attention pool | Cab Franc | 0.898 ± 0.026 | 0.889 ± 0.046 |
| small ResNet, attention pool | Chardonnay | 0.946 ± 0.018 | 0.886 ± 0.047 |
| small ResNet, attention pool | Vidal | 0.809 ± 0.081 | 0.872 ± 0.029 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 225.0 | 0.6 | 14.6 | 7.8 |
| small ResNet, attention pool | Cab Franc | 6.4 | 224.4 | 5.4 | 13.8 |
| small ResNet, attention pool | Chardonnay | 5.4 | 0.4 | 236.6 | 7.6 |
| small ResNet, attention pool | Vidal | 9.4 | 27.4 | 11.0 | 202.2 |
