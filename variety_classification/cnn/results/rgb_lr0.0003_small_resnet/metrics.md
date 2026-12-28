# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.905 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.965 ± 0.015 | 0.910 ± 0.033 |
| small ResNet, mean pool | Cab Franc | 0.907 ± 0.016 | 0.891 ± 0.017 |
| small ResNet, mean pool | Chardonnay | 0.960 ± 0.020 | 0.917 ± 0.027 |
| small ResNet, mean pool | Vidal | 0.786 ± 0.051 | 0.901 ± 0.027 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 239.4 | 0.4 | 5.0 | 3.2 |
| small ResNet, mean pool | Cab Franc | 4.0 | 226.8 | 6.4 | 12.8 |
| small ResNet, mean pool | Chardonnay | 4.2 | 0.2 | 240.0 | 5.6 |
| small ResNet, mean pool | Vidal | 15.6 | 27.2 | 10.6 | 196.6 |
