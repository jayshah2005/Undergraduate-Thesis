# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.900 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.949 ± 0.049 | 0.916 ± 0.022 |
| small ResNet, mean pool | Cab Franc | 0.905 ± 0.026 | 0.879 ± 0.010 |
| small ResNet, mean pool | Chardonnay | 0.966 ± 0.007 | 0.913 ± 0.022 |
| small ResNet, mean pool | Vidal | 0.781 ± 0.067 | 0.891 ± 0.033 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 235.4 | 3.2 | 6.6 | 2.8 |
| small ResNet, mean pool | Cab Franc | 3.2 | 226.2 | 5.4 | 15.2 |
| small ResNet, mean pool | Chardonnay | 2.6 | 0.2 | 241.6 | 5.6 |
| small ResNet, mean pool | Vidal | 16.0 | 27.6 | 11.2 | 195.2 |
