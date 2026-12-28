# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.879 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.883 ± 0.037 | 0.890 ± 0.018 |
| small ResNet, attention pool | Cab Franc | 0.877 ± 0.016 | 0.895 ± 0.029 |
| small ResNet, attention pool | Chardonnay | 0.949 ± 0.021 | 0.866 ± 0.018 |
| small ResNet, attention pool | Vidal | 0.809 ± 0.037 | 0.869 ± 0.027 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 219.0 | 1.4 | 19.8 | 7.8 |
| small ResNet, attention pool | Cab Franc | 7.4 | 219.2 | 6.4 | 17.0 |
| small ResNet, attention pool | Chardonnay | 7.2 | 0.0 | 237.2 | 5.6 |
| small ResNet, attention pool | Vidal | 12.6 | 24.4 | 10.8 | 202.2 |
