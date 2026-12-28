# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.899 ± 0.008 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.953 ± 0.027 | 0.908 ± 0.020 |
| small ResNet, mean pool | Cab Franc | 0.889 ± 0.003 | 0.890 ± 0.032 |
| small ResNet, mean pool | Chardonnay | 0.957 ± 0.007 | 0.913 ± 0.027 |
| small ResNet, mean pool | Vidal | 0.798 ± 0.023 | 0.885 ± 0.013 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 236.4 | 0.6 | 6.0 | 5.0 |
| small ResNet, mean pool | Cab Franc | 5.4 | 222.2 | 8.2 | 14.2 |
| small ResNet, mean pool | Chardonnay | 4.0 | 0.0 | 239.2 | 6.8 |
| small ResNet, mean pool | Vidal | 14.6 | 27.2 | 8.8 | 199.4 |
